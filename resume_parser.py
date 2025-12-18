import re
import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "java", "c++", "sql", "html", "css",
    "machine learning", "deep learning", "nlp"
]

EDU_KEYWORDS = [
    "b.tech", "bachelor", "m.tech", "master",
    "degree", "engineering"
]

def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Not Found"

def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else "Not Found"

def extract_phone(text):
    match = re.search(r'\+?\d[\d\s\-]{8,}', text)
    return match.group(0) if match else "Not Found"

def extract_skills(text):
    return [skill for skill in SKILLS if skill in text]

def extract_education(text):
    return [edu for edu in EDU_KEYWORDS if edu in text]

def extract_experience(text):
    keywords = ["experience", "intern", "worked", "company"]
    for k in keywords:
        if k in text:
            return "Experience Mentioned"
    return "Fresher / Not Mentioned"

def parse_resume(text):
    return {
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Phone": extract_phone(text),
        "Skills": extract_skills(text),
        "Education": extract_education(text),
        "Experience": extract_experience(text)
    }