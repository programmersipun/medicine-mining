# Medicine Mining — Demo

This is a minimal demo web app that extracts medicine names from pasted text or uploaded text files using an exact-match list.

## Quick start

1. Create a Python virtual environment and activate it.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run the app:

```powershell
python app.py
```

3. Open http://127.0.0.1:5000 in your browser.

## Notes
- This demo uses a small `medicines.json` list and simple exact matching. For production-grade mining, integrate NLP libraries (spaCy, scispaCy) or a named-entity recognizer and expand the medicines database.
- If you want, I can improve extraction (fuzzy matching, ontologies, UMLS, scispaCy) next.
