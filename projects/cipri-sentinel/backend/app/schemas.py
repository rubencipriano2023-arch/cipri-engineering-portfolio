from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class AssetCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    asset_type: str = Field(default="server", max_length=60)
    owner: str = Field(default="Unassigned", max_length=120)
    environment: str = Field(default="production", max_length=40)
    internet_facing: bool = False
    criticality: int = Field(default=3, ge=1, le=5)
    vulnerability_count: int = Field(default=0, ge=0, le=100000)
    notes: str = Field(default="", max_length=2000)

class AssetUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=160)
    asset_type: str | None = Field(default=None, max_length=60)
    owner: str | None = Field(default=None, max_length=120)
    environment: str | None = Field(default=None, max_length=40)
    internet_facing: bool | None = None
    criticality: int | None = Field(default=None, ge=1, le=5)
    vulnerability_count: int | None = Field(default=None, ge=0, le=100000)
    notes: str | None = Field(default=None, max_length=2000)

class AssetRead(AssetCreate):
    id: int
    risk_score: float
    risk_level: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class DashboardSummary(BaseModel):
    total_assets: int
    internet_facing_assets: int
    critical_assets: int
    high_risk_assets: int
    average_risk_score: float
