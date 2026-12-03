import csv
import io
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from .config import settings
from .database import Base, engine, get_db
from .models import Asset
from .risk import calculate_risk
from .schemas import AssetCreate, AssetRead, AssetUpdate, DashboardSummary

@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.app_name, version="0.1.0", description="Asset inventory and risk prioritisation demonstrator.", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",")], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"status": "ok", "service": "cipri-sentinel-api", "version": app.version}

def to_asset(data: AssetCreate) -> Asset:
    score, level = calculate_risk(data.criticality, data.vulnerability_count, data.internet_facing, data.environment)
    return Asset(**data.model_dump(), risk_score=score, risk_level=level)

@app.post("/api/assets", response_model=AssetRead, status_code=201)
def create_asset(payload: AssetCreate, db: Session = Depends(get_db)):
    asset = to_asset(payload)
    db.add(asset); db.commit(); db.refresh(asset)
    return asset

@app.get("/api/assets", response_model=list[AssetRead])
def list_assets(q: str | None = None, risk_level: str | None = None, db: Session = Depends(get_db)):
    stmt = select(Asset).order_by(Asset.risk_score.desc(), Asset.name.asc())
    if q:
        stmt = stmt.where(Asset.name.ilike(f"%{q}%"))
    if risk_level:
        stmt = stmt.where(func.lower(Asset.risk_level) == risk_level.lower())
    return list(db.scalars(stmt).all())

@app.get("/api/assets/{asset_id}", response_model=AssetRead)
def get_asset(asset_id: int, db: Session = Depends(get_db)):
    asset = db.get(Asset, asset_id)
    if not asset: raise HTTPException(404, "Asset not found")
    return asset

@app.patch("/api/assets/{asset_id}", response_model=AssetRead)
def update_asset(asset_id: int, payload: AssetUpdate, db: Session = Depends(get_db)):
    asset = db.get(Asset, asset_id)
    if not asset:
        raise HTTPException(404, "Asset not found")
    changes = payload.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(asset, field, value)
    score, level = calculate_risk(asset.criticality, asset.vulnerability_count, asset.internet_facing, asset.environment)
    asset.risk_score, asset.risk_level = score, level
    db.commit()
    db.refresh(asset)
    return asset

@app.delete("/api/assets/{asset_id}", status_code=204)
def delete_asset(asset_id: int, db: Session = Depends(get_db)):
    asset = db.get(Asset, asset_id)
    if not asset: raise HTTPException(404, "Asset not found")
    db.delete(asset); db.commit()

@app.get("/api/dashboard", response_model=DashboardSummary)
def dashboard(db: Session = Depends(get_db)):
    assets = list(db.scalars(select(Asset)).all())
    total = len(assets)
    return DashboardSummary(
        total_assets=total,
        internet_facing_assets=sum(a.internet_facing for a in assets),
        critical_assets=sum(a.criticality >= 4 for a in assets),
        high_risk_assets=sum(a.risk_level in {"High", "Critical"} for a in assets),
        average_risk_score=round(sum(a.risk_score for a in assets) / total, 1) if total else 0.0,
    )

@app.post("/api/import/csv")
async def import_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(400, "Upload a .csv file")
    raw = await file.read()
    if len(raw) > 2_000_000: raise HTTPException(413, "CSV exceeds 2 MB limit")
    try:
        text = raw.decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(text))
        required = {"name", "asset_type", "owner", "environment", "internet_facing", "criticality", "vulnerability_count"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")
        created = []
        for row in reader:
            data = AssetCreate(
                name=row["name"], asset_type=row["asset_type"] or "server", owner=row["owner"] or "Unassigned",
                environment=row["environment"] or "production", internet_facing=row["internet_facing"].strip().lower() in {"true", "1", "yes"},
                criticality=int(row["criticality"]), vulnerability_count=int(row["vulnerability_count"]), notes=row.get("notes", "") or "")
            created.append(to_asset(data))
        db.add_all(created); db.commit()
        return {"imported": len(created)}
    except (UnicodeDecodeError, ValueError, TypeError) as exc:
        db.rollback()
        raise HTTPException(400, f"Invalid CSV: {exc}") from exc
