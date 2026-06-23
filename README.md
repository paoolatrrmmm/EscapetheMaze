# Quiz Python AI

Sito web Flask per un quiz dinamico su Python, intelligenza artificiale, computer vision e NLP.

## Funzionalita'

- Home page con widget meteo a 3 giorni.
- API Flask `/api/weather` per generare le previsioni.
- Registrazione con login unico, nickname, password e conferma password.
- Login e logout.
- Quiz accessibile solo agli utenti connessi.
- Domande casuali con 4 opzioni di risposta.
- Punteggio totale salvato nel database dal momento della registrazione.
- Classifica aggiornata in base ai punti dei giocatori.
- Menu di navigazione e footer con il nome dello sviluppatore.
- Database SQLite gestito automaticamente dall'app.

## Struttura principale

```text
.
├── app.py
├── quiz.db              # creato automaticamente al primo avvio
├── requirements.txt
├── static/
│   ├── style.css
│   └── weather.js
└── templates/
    ├── base.html
    ├── home.html
    ├── leaderboard.html
    ├── login.html
    ├── quiz.html
    └── register.html
```

Il file `main.py` del vecchio gioco PgZero e' ancora presente, ma l'app del compito si avvia da `app.py`.

## Avvio locale

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Poi aprire:

```text
http://127.0.0.1:5000
```

## PythonAnywhere

1. Caricare la cartella del progetto nel cloud.
2. Installare le dipendenze con `pip install -r requirements.txt`.
3. Nel file WSGI di PythonAnywhere importare `application` da `app.py`.
4. Ricaricare la web app.

Esempio WSGI:

```python
import sys

project_home = "/home/tuo_username/Kod_py_base"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from app import application
```
# EscapetheMaze
# EscapetheMaze
