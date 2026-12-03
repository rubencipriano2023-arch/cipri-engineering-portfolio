
<p align="center">
  <img
    src="assets/cipri-engineering-banner.png"
    alt="CIPRI Engineering Portfolio"
    width="100%"
  />
</p>

---

# CIPRI Engineering Portfolio

**Software engineering · Cybersecurity · Robotics simulation · Mobile · Applied AI**

A curated engineering portfolio containing five independent projects. The repository is designed to be inspectable: each project documents its problem, architecture, setup, tests, design decisions and known limitations.

> **Portfolio status:** research and MVP implementations. These projects demonstrate engineering practices and learning; they are not represented as certified aviation, enterprise-security, medical or production systems.

## Projects

| Project | Focus | Main stack | Current scope |
|---|---|---|---|
| [CIPRI AEROSYS](projects/cipri-aerosys/README.md) | Flight dynamics, guidance and control research | Python, NumPy, pytest | 6-DOF simulation prototype, telemetry, experiments |
| [CIPRI SENTINEL](projects/cipri-sentinel/README.md) | Defensive cyber exposure and risk prioritisation | Python, FastAPI, SQLite, React, TypeScript, Docker | API + dashboard MVP; CSV-oriented risk workflow |
| [CIPRI CLOUD](projects/cipri-cloud/README.md) | Backend engineering and REST API design | Python, FastAPI, Pydantic, Docker | Task API reference implementation; in-memory persistence |
| [CIPRI MOBILE](projects/cipri-mobile/README.md) | Native Android application development | Kotlin, Jetpack Compose, Gradle | Interactive Android portfolio catalogue |
| [CIPRI INTELLIGENCE](projects/cipri-intelligence/README.md) | Applied machine learning and evaluation | Python, NumPy, scikit-learn, joblib | Reproducible tabular classification baseline |

## Repository map

```text
CIPRI-PORTFOLIO/
├── .github/                 # CI, dependency updates, issue templates
├── docs/                    # Portuguese engineering and interview guides
├── projects/
│   ├── cipri-aerosys/       # Simulation and control research
│   ├── cipri-sentinel/      # Defensive cybersecurity MVP
│   ├── cipri-cloud/         # REST API service
│   ├── cipri-mobile/        # Android / Jetpack Compose app
│   └── cipri-intelligence/  # Machine-learning baseline
├── Makefile
└── scripts/                 # Local verification helpers
```

## Quick start

Requirements depend on the project. For Python projects, use Python 3.11 or newer and create an isolated virtual environment.

```bash
# Clone after creating the GitHub repository
 git clone https://github.com/rubencipriano2023-arch/cipri-engineering-portfolio.git
 cd cipri-engineering-portfolio

# Run the Python test suites (dependencies must be installed per project)
make test-python
```

See each project README for exact installation and run commands. Android development requires Android Studio, a compatible JDK and Android SDK. SENTINEL's frontend requires Node.js and npm.

## Quality and verification

- Python test suites are kept inside their respective projects.
- GitHub Actions runs the Python suites independently and builds the Android app when Android tooling is available on the runner.
- Projects document what has and has not been tested in this environment.
- No secrets, production credentials or real customer data belong in this repository.

## Engineering principles

1. **Reproducibility:** pinned or bounded dependencies, deterministic seeds where appropriate, repeatable commands.
2. **Traceability:** architecture, validation strategy, test cases and known limitations are documented.
3. **Security:** defensive-only security scope, environment-based configuration, no committed credentials.
4. **Honest claims:** a passing unit test is not a production certification; a simulation is not flight validation; a model metric is not proof of generalisation.
5. **Maintainability:** focused modules, clear naming, automated checks and explicit interfaces.

## Learning and interview preparation

- [Engineering glossary in Portuguese](docs/ENGINEERING_GLOSSARY_PT.md)
- [Portfolio roadmap and maturity definitions](docs/PORTFOLIO_ROADMAP.md)
- [How to present these projects in an interview](docs/INTERVIEW_GUIDE_PT.md)
- [Publication checklist](docs/PUBLICATION_CHECKLIST.md)

## Contact

Portfolio site: [ciprianodigital.pt](https://ciprianodigital.pt)

For technical questions, open a GitHub issue with the relevant project name and a reproducible description. Do not include secrets or sensitive data.

## Disclaimer

This repository is an educational and professional portfolio. AEROSYS must never be connected to or used to control a real aircraft. SENTINEL is not a substitute for a professional security assessment. INTELLIGENCE uses a public educational dataset and must not be used for clinical decisions. CLOUD is a reference API with in-memory storage and no authentication. MOBILE is an Android demonstration app and does not claim iOS support.
