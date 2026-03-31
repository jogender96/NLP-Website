# NLP-Website

A Flask-based web application that provides NLP (Natural Language Processing) tools including:

- **Named Entity Recognition (NER)** — Identifies people, organizations, locations, dates, etc. using spaCy
- **Sentiment Analysis** — Determines if text is Positive, Negative, or Neutral using TextBlob
- **Abuse Detection** — Flags abusive/offensive language using keyword matching + sentiment analysis

## Features
- User registration and login system (JSON-based)
- Session-based authentication
- Three NLP tools accessible from a profile dashboard

## Tech Stack
- **Backend:** Python, Flask
- **NLP:** spaCy, TextBlob
- **Database:** JSON file-based storage
- **Frontend:** HTML, Jinja2 templates

## Setup
```bash
pip install flask spacy textblob
python -m spacy download en_core_web_sm
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.
