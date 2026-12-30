# ciao

App FastAPI minima (CI/CD su Raspberry Pi 5). Codice in `app/`, test in `tests/`.
La versione sta solo in `app/__init__.py`.

## Ambiente
    python3 -m venv .venv
    .venv/bin/pip install -r requirements-dev.txt

## Test
    .venv/bin/pytest

## Avvio locale
    .venv/bin/uvicorn app.main:app --reload --port 8000

## Docker
    docker build -t ciao .
    docker run --rm -p 8000:8000 ciao
    curl http://127.0.0.1:8000/salute

## Dipendenze
Tutte fissate con `==`, anche le transitive: `requirements.txt` per l'esecuzione,
`requirements-dev.txt` per i test.
