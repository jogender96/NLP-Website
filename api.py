# api.py - NLP API functions using spaCy and TextBlob (runs locally, no internet/API key needed!)
import spacy
from textblob import TextBlob

# Load the spaCy English NLP model (downloaded via: python -m spacy download en_core_web_sm)
nlp = spacy.load("en_core_web_sm")


def ner(text: str):
    """
    Perform Named Entity Recognition (NER) on the given text.
    Uses spaCy to find real entities like Person, Organization, Location, Date, etc.
    Returns a dict with 'entities' key containing a list of found entities.
    """
    # Process the text through spaCy's NLP pipeline
    doc = nlp(text)

    # Extract all named entities found by spaCy
    entities = []
    for ent in doc.ents:
        entities.append({
            "name": ent.text,        # The actual entity text (e.g. "Barack Obama")
            "category": ent.label_    # The entity type (e.g. "PERSON", "ORG", "GPE", "DATE")
        })

    return {"entities": entities}


def sentiment_analysis(text: str):
    """
    Perform Sentiment Analysis on the given text.
    Uses TextBlob to determine if text is Positive, Negative, or Neutral.
    Also returns a polarity score from -1 (very negative) to +1 (very positive).
    """
    # Create a TextBlob object from the input text
    blob = TextBlob(text)

    # Get the polarity score: ranges from -1.0 (negative) to 1.0 (positive)
    polarity = round(blob.sentiment.polarity, 2)

    # Get the subjectivity score: ranges from 0.0 (objective/factual) to 1.0 (subjective/opinion)
    subjectivity = round(blob.sentiment.subjectivity, 2)

    # Classify the sentiment based on polarity score
    if polarity > 0:
        sentiment = "Positive 😊"
    elif polarity < 0:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"

    return {
        "sentiment": sentiment,
        "polarity": polarity,
        "subjectivity": subjectivity
    }


def abuse_detection(text: str):
    """
    Detect abusive or offensive language in the given text.
    Uses a keyword-based approach to flag potentially abusive words.
    Returns whether abuse was detected and which words were flagged.
    """
    # List of abusive/offensive keywords to check against (lowercase)
    abusive_words = [
        "stupid", "idiot", "fool", "dumb", "hate", "ugly", "loser",
        "shut up", "kill", "die", "trash", "worthless", "pathetic",
        "moron", "jerk", "damn", "hell", "crap", "suck", "disgusting",
        "horrible", "terrible", "awful", "nasty", "toxic", "abuse",
        "violent", "attack", "threat", "bully", "harass"
    ]

    # Convert text to lowercase for comparison
    text_lower = text.lower()

    # Find all abusive words present in the text
    flagged_words = []
    for word in abusive_words:
        if word in text_lower:
            flagged_words.append(word)

    # Also use TextBlob polarity — very negative text is likely abusive
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 2)

    # Determine if the text is abusive
    if len(flagged_words) > 0:
        is_abusive = True
        severity = "High 🔴" if len(flagged_words) >= 3 else "Medium 🟡" if len(flagged_words) >= 2 else "Low 🟢"
    elif polarity < -0.5:
        is_abusive = True
        flagged_words = ["(detected by negative sentiment)"]
        severity = "Medium 🟡"
    else:
        is_abusive = False
        severity = "None ✅"

    return {
        "is_abusive": is_abusive,
        "severity": severity,
        "flagged_words": flagged_words,
        "polarity": polarity
    }
