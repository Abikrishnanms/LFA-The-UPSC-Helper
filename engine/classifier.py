import re
from typing import Dict, Any

def classify_question(question_text: str) -> Dict[str, Any]:
    text_lower = question_text.lower().strip()
    
    # GS-IV Ethics indicators
    is_case_study = any(k in text_lower for k in ["case study", "you are an officer", "district magistrate", "what options do you have"])
    is_ethics = any(k in text_lower for k in ["attitude", "aptitude", "probity", "corruption", "empathy", "emotional intelligence", "code of conduct", "ethics", "moral"])
    
    # GS-II Polity / IR indicators
    is_gs2 = any(k in text_lower for k in ["constitution", "fundamental rights", "judicial review", "federalism", "parliament", "governance", "bilateral", "foreign policy", "unsc", "panchayati raj", "welfare scheme"])
    
    # GS-III Economy / S&T / Env indicators
    is_gs3 = any(k in text_lower for k in ["gdp", "fiscal", "inflation", "climate change", "biodiversity", "renewable energy", "cyber security", "ai ", "disaster management", "agri-tech", "msp"])
    
    # GS-I History / Geo / Society indicators
    is_gs1 = any(k in text_lower for k in ["bhakti movement", "swadeshi", "monsoon", "urbanization in india", "caste system", "plate tectonics", "temple architecture", "freedom struggle"])
    
    # Check for Essay characteristics: quote-like, abstract, statement without explicit sub-questions
    is_short_statement = len(question_text.split()) < 30 and not any(k in text_lower for k in ["sub-clause", "enumerate", "differentiate", "calculate"])
    is_philosophical = any(k in text_lower for k in [
        "outsourced", "perception", "wantlessness", "materialism", "rational is real",
        "self-discovery", "chimera", "utopian", "reflection of you", "awareness of me",
        "mindfulness", "truth", "justice", "destiny", "courage", "knowledge", "freedom"
    ]) or ("." in question_text and not "?" in question_text) or is_short_statement
    
    if is_case_study:
        return {"mode": "GS_MAINS", "paper": "GS-IV", "type": "Ethics Case Study"}
    elif is_ethics:
        return {"mode": "GS_MAINS", "paper": "GS-IV", "type": "Ethics Theory"}
    elif is_gs2:
        return {"mode": "GS_MAINS", "paper": "GS-II", "type": "Polity & Governance"}
    elif is_gs3:
        return {"mode": "GS_MAINS", "paper": "GS-III", "type": "Economy & Environment"}
    elif is_gs1:
        return {"mode": "GS_MAINS", "paper": "GS-I", "type": "History & Geography"}
    elif is_philosophical or is_short_statement:
        return {"mode": "ESSAY", "paper": "Essay", "type": "Philosophical / Abstract"}
    else:
        return {"mode": "GS_MAINS", "paper": "GS-II", "type": "Analytical General Studies"}

def extract_question_dna(question_text: str, classification: Dict[str, Any]) -> Dict[str, Any]:
    mode = classification["mode"]
    paper = classification["paper"]
    q_type = classification["type"]
    
    text_lower = question_text.lower()
    
    # Directives check
    directive = "Examine / Discuss"
    for d in ["critically analyze", "critically examine", "discuss", "elucidate", "evaluate", "comment", "examine", "analyze"]:
        if d in text_lower:
            directive = d.title()
            break
            
    marks = 250 if mode == "ESSAY" else 15
    word_limit = 1000 if mode == "ESSAY" else 250
    
    keywords = [w.strip(".,;:\"'()?") for w in question_text.split() if len(w) > 4 and w.lower() not in ["which", "their", "there", "about", "would", "should", "could", "these", "those"]][:8]
    
    return {
        "examination": "UPSC CSE Mains",
        "paper": paper,
        "section": "Section A",
        "questionType": q_type,
        "subject": "Essay Paper" if mode == "ESSAY" else f"General Studies ({paper})",
        "topic": "Philosophical & Abstract Themes" if mode == "ESSAY" else "Governance & Policy",
        "subtopic": "Human Agency & Modernity" if mode == "ESSAY" else "Contemporary Affairs",
        "directive": directive,
        "marks": marks,
        "wordLimit": word_limit,
        "difficulty": "High" if mode == "ESSAY" else "Medium-High",
        "nature": "Contemporary / Abstract" if mode == "ESSAY" else "Hybrid (Static + Current)",
        "coreTheme": question_text[:80] + "..." if len(question_text) > 80 else question_text,
        "keywords": keywords,
        "centralTension": "Human Autonomy vs External Determinism" if mode == "ESSAY" else "Policy Objectives vs Ground Reality",
        "expectedDepth": "Deep philosophical dialectic with multidimensional real-world synthesis." if mode == "ESSAY" else "Structured multi-perspective analysis with empirical evidence."
    }
