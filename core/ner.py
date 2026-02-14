import spacy
nlp = spacy.load("en_core_web_lg")

def extract_entities(text):
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]
