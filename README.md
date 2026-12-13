# Dizzy Creek Market & Growth Intelligence

A client-facing Streamlit dashboard for competitive positioning, product pricing, marketing priorities, restaurant and wholesale opportunities, freezer retail feasibility, and financial planning.

## Run locally

Python 3.12 is the tested runtime.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open http://127.0.0.1:8501 . On Windows, activate with `.venv\Scripts\activate`.

## Report sections

- Overview
- Competitor comparison: United States, New York and New Jersey
- Product pricing and competitor price availability
- Marketing priorities
- Sales and regional opportunities
- Freezer retail formats, supplier comparisons and pilot planning
- Financial scenarios, break-even and simple cash recovery
- Business Growth Strategy

Choose a market, competitor or product where relevant. Presentation mode follows the report narrative. Financial inputs start blank and remain in the current browser session.

## Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
```

## Repository contents

This repository contains the runnable client application and the research fields required by its views. Internal research archives, stakeholder instruction files, original workbooks, local paths, private working notes, credentials and development environments are excluded. The complete original project remains in its local archive.

Public prices and programmes are qualified in the relevant views. Missing prices remain unavailable. Financial outputs are calculated from user-entered scenarios. No market share, customer demand or achieved financial performance is inferred from competitor listings.

## Hosting

This is the public client-data edition, configured for Streamlit Community Cloud. Deploy the `main` branch with `app.py` as the entry point and Python 3.12. Public mode validates that the included dataset is the client export before rendering; the original internal research dataset is not included.

Financial inputs remain session-scoped and are not written to the repository or a database. For restricted hosting, set `DCC_AUTH_MODE="oidc"`, configure the identity provider in the host secret store and set `DCC_ALLOWED_EMAILS` to an explicit authorized-email allowlist. Do not commit credentials.
