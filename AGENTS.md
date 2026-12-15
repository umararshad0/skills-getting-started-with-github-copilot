# Agent instructions

## Project structure

- The FastAPI application and in-memory activity data are in `src/app.py`.
- The browser client is in `src/static/` (`index.html`, `app.js`, and `styles.css`); keep it aligned with the API routes and response data.
- This repository is also a GitHub Skills exercise. Treat `.github/steps/`, `.github/workflows/`, and `.github/images/` as lesson and exercise infrastructure; change them only when the request concerns the exercise content or automation.
- Activity data is intentionally in memory and resets when the server restarts. Keep that behavior unless persistence is explicitly requested.

## Development and verification

- From the repository root, run the app with `uvicorn src.app:app --reload --reload-include 'src/static/*'`. The API docs are available at `/docs`.
- `pytest.ini` configures the repository root on the Python path. When tests are present or added, run the relevant tests with `python -m pytest`; if adding the test suite, declare `pytest` in `requirements.txt`.
- No lint or formatting command is configured; follow the existing Python and browser JavaScript style.
