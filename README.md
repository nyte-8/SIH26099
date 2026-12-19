# Unified Material Master

A small Flask app for standardizing material descriptions, spotting likely duplicates, and keeping a shared material-code library. It has a browser UI, a SQLite database, and an optional LM Studio connection; without LM Studio it uses its built-in offline fallback.

## Run it locally

From PowerShell:

```powershell
cd C:\Users\shree\Code\SIH26099
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). The app creates its SQLite database on startup. Stop it with `Ctrl+C`.
If prompted to sign in, the local demo admin is `admin` / `admin`; don't keep those credentials on a deployed instance.

If PowerShell blocks virtual-environment activation, skip activation and run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

LM Studio is optional. To use it, start its local server (default `http://localhost:1234`) before launching the app. If yours uses a different address or model, set `LM_STUDIO_HOST` or `LM_STUDIO_MODEL` in the same terminal first.

## Project layout

- `app.py` serves the website and API.
- `static/` contains the page, styles, and browser-side code.
- `matching.py`, `gemma_helper.py`, and `categories.py` handle material processing.
- `database.py` stores records in SQLite; `units.py` normalizes units.
- `erp_adapters.py` contains ERP integration adapters.
- `main.py` is the optional CSV batch entry point (expects a `dataset.csv` in the project root).

That's the setup. Once the server is running, use the site in your browser.
