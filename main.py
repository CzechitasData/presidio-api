from fastapi import FastAPI
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
import spacy

app = FastAPI()

nlp = spacy.load("en_core_web_lg")

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

@app.post("/analyze")
def analyze_text(payload: dict):
    text = payload.get("text", "")

    results = analyzer.analyze(
        text=text,
        entities=["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "ORGANIZATION", "LOCATION"],
        language="en"
    )

    pii_list = []
    for r in results:
        pii_list.append({
            "entity_type": r.entity_type,
            "value": text[r.start:r.end],
            "start": r.start,
            "end": r.end
        })

    clean = anonymizer.anonymize(text=text, analyzer_results=results)

    return {
        "pii": pii_list,
        "clean_text": clean.text
    }
