from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app import __version__

app = FastAPI(title="ciao", version=__version__)


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <title>Ciao</title>
</head>
<body>
  <h1>Ciao, questa versione è arrivata da sola</h1>
  <p>Versione {__version__}</p>
</body>
</html>
"""


@app.get("/salute")
def salute() -> dict[str, str]:
    return {"stato": "ok"}
