import spacy
from rapidfuzz import fuzz
import json

from utils.database import add_data

nlp = spacy.load("en_core_web_sm")

def load_config(path):
    with open(path,"r") as file:
        return json.load(file)

config=load_config("utils/skills_config.json")
required_skills=config.get("required_skills",[])
candidate_name="Unknown"
cities=config.get("cities",[])
organizations=config.get("organizations",[])

def extract_name(resume_text):
    first_section = "\n".join(resume_text.split("\n")[:3])
    doc = nlp(first_section)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Unknown"

def convert_to_words(resume_text):
    words=resume_text.split()
    doc=nlp(resume_text)
    cleaned_words=[]
    for token in doc:
        if not token.is_stop and not token.is_punct:
            cleaned_words.append(token.text)
        else:
            continue

    print("cleaned words")
    print(cleaned_words)
    return words,cleaned_words

def compare_skills(required_skills,cleaned_words,resume_text):
    cleaned_set=set(word.lower() for word in cleaned_words)
    matched_skills=[]
    for skill in required_skills:
        for word in cleaned_set:
            if skill.lower()==word.lower():
                matched_skills.append(skill)
    fuzzy_matched_skills=[]
    for skill in required_skills:
        weightage=fuzz.partial_ratio(skill,resume_text)
        if weightage>80:
            fuzzy_matched_skills.append(skill)
    return matched_skills,fuzzy_matched_skills

def calculate_score(required_skills,matched_skills,fuzzy_matched_skills):
    total_required_skills=len(required_skills)
    matched_count=len(matched_skills)
    fuzzy_matched_count=len(fuzzy_matched_skills)
    if total_required_skills==0:
        raise ValueError("required skills is empty")
    score=(matched_count / total_required_skills) * 100
    fuzzy_score=(fuzzy_matched_count/total_required_skills)*100
    return score,fuzzy_score

def entity_extraction(cleaned_words):
    locations=[]
    orgs=[]
    for word in cleaned_words:
        for city in cities:
            if word.lower()==city.lower():
                locations.append(city)
        for org in organizations:
            if word.lower()==org.lower():
                orgs.append(org)
    return locations,orgs

def resume_validation(words,matched_skills,locations):
    warnings=[]
    if len(words)<30:
        warnings.append("Resume is too short")
    if len(matched_skills)==0:
        warnings.append("No required skill matched")
    if not locations:
        warnings.append("Location not found")

    return warnings

def analyze_resume(resume_text):
    words,cleaned_words=convert_to_words(resume_text)
    matched_skills,fuzzy_matched_skills=compare_skills(required_skills,cleaned_words,resume_text)
    score,fuzzy_score=calculate_score(required_skills,matched_skills,fuzzy_matched_skills)
    locations,orgs=entity_extraction(cleaned_words)
    warnings=resume_validation(words, matched_skills, locations)
    name=extract_name(resume_text)
    print("name",name)
    result= {
         "candidate_name": name,
            "word_count": len(words),
            "matched_skills": matched_skills,
            "match_score": score,
            "fuzzy_match_score":fuzzy_score,
            "entities": {
                "locations":locations,
                "organizations": orgs
            },
            "warnings": warnings
    }
    success,db_message=add_data(result)
    print(f"Success:{success}")
    print(f"message:{db_message}")

    return result



