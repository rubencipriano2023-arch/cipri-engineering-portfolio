# Portfolio roadmap

## Included now
- Five separate project directories and individual READMEs.
- Technical guide in European Portuguese.
- Existing AEROSYS research simulator and SENTINEL defensive exposure MVP.
- New CLOUD API, MOBILE Android starter and INTELLIGENCE ML baseline.

## Verification status
- AEROSYS: automated test suite executed successfully (16 passed).
- SENTINEL backend: automated test suite executed successfully (4 passed).
- CLOUD, INTELLIGENCE: tests are included; run in a clean environment using each README's install instructions.
- MOBILE: source and Gradle configuration supplied; Android SDK/device build not executed in this environment.

## Recommended next iterations
1. CLOUD: replace in-memory repository with PostgreSQL, add auth, migrations, integration tests and observability.
2. SENTINEL: add CSV import validation, richer risk model, audit trail, role-based access and threat-model documentation.
3. MOBILE: introduce ViewModel/StateFlow, navigation, persistence, API integration and UI tests; create a separate iOS target if required.
4. INTELLIGENCE: add cross-validation, calibration, fairness analysis, model persistence and experiment tracking.
5. AEROSYS: compare with a trusted simulator and reference data; improve model fidelity and document uncertainty.
