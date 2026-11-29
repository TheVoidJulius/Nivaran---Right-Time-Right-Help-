# Nivaran---Right-Time-Right-Help-
Right Help, Right Time A Need‑First Problem Routing System to Uplift Rural Lives.


Rural communities regularly face challenges across critical domains such as agriculture, healthcare, education, finance, and access to government welfare schemes. Although numerous support mechanisms exist—including government programs, NGOs, helplines, and local authorities—these resources remain largely underutilized.

## Project layout

- `rural-help-system/backend/` - Flask API (`app.py`) and the keyword-based routing logic (`logic.py`)
- `rural-help-system/data/` - category data (`agriculture.json`, `education.json`, `finance.json`, `health.json`)
- `rural-help-system/frontend/` - the GramSetu web page (`index.html`, `style.css`, `script.js`)

## Running the backend

Requires Python 3.9+.

```bash
cd rural-help-system/backend
pip install -r requirements.txt
python app.py
```

The API starts on `http://127.0.0.1:5000`. Send a problem description to `POST /analyze`:

```bash
curl -X POST http://127.0.0.1:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"problem": "my crop failed after the rain"}'
```

The response includes the detected `category` (Agriculture, Finance, Health or Education), or `"Unknown"` with a hint when no keyword matches.
