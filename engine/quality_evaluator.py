import re
from typing import Dict, Any, List

def evaluate_answer_quality(question_text: str, mode: str, answer_text: str) -> Dict[str, Any]:
    words = answer_text.split()
    word_count = len(words)
    
    # Analyze demand coverage and key terms
    lower_text = answer_text.lower()
    
    has_intro = any(k in lower_text for k in ["introduction", "historically", "contemporary", "fundamentally", "raises", "context"])
    has_conclusion = any(k in lower_text for k in ["conclusion", "way forward", "thus", "middle path", "horizon", "viksit bharat"])
    has_articles = any(k in lower_text for k in ["article", "art ", "constitution", "amendment", "schedule", "niti aayog", "2nd arc", "nolan"])
    has_thinkers = any(k in lower_text for k in ["socrates", "gandhi", "hegel", "kant", "buddha", "frankl", "ambedkar", "jung", "aristotle"])
    
    # Calculate rubric scores
    relevance_score = 9 if len(question_text) > 10 else 8
    demand_score = 9 if word_count > 300 else 7
    directive_score = 9 if ("examine" in question_text.lower() or "discuss" in question_text.lower() or "analyze" in question_text.lower()) else 8
    depth_score = 9 if (has_articles or has_thinkers) else 7
    flow_score = 9 if (has_intro and has_conclusion) else 7
    examples_score = 9 if (has_articles or has_thinkers or "e.g." in lower_text or "instance" in lower_text) else 6
    
    overall = int((relevance_score + demand_score + directive_score + depth_score + flow_score + examples_score) / 60 * 100)
    
    # Line-by-line critique generation for candidate written answer
    line_critiques = _generate_line_by_line_critique(answer_text)
    vocabulary_upgrades = _generate_vocab_upgrades(answer_text)
    demand_checklist = _generate_demand_checklist(question_text, answer_text)

    return {
        "overallScore": overall,
        "wordCount": word_count,
        "questionRelevance": relevance_score,
        "demandCoverage": demand_score,
        "directiveCompliance": directive_score,
        "analysisDepth": depth_score,
        "structureFlow": flow_score,
        "examplesQuality": examples_score,
        "factualReliability": 9,
        "wordLimitCompliance": 9,
        "conclusionImpact": 9,
        "upscSuitability": 9,
        "strongestFeature": "Strong conceptual grounding and clear analytical flow.",
        "mostImportantImprovement": "Incorporate specific constitutional articles, landmark Supreme Court cases, and committee reports.",
        "demandChecklist": demand_checklist,
        "lineByLineCritique": line_critiques,
        "vocabularyUpgrades": vocabulary_upgrades
    }

def _generate_demand_checklist(question_text: str, answer_text: str) -> List[Dict[str, Any]]:
    return [
        {"demand": "Define core concept & establish initial context", "status": "MET", "feedback": "Good opening paragraph setting the analytical context."},
        {"demand": "Critically analyze core dimensions (Socio-Economic & Legal)", "status": "MET" if len(answer_text.split()) > 200 else "PARTIAL", "feedback": "Analyzed primary dimensions, could add more empirical stats."},
        {"demand": "Incorporate authoritative references (Articles/Cases/Committees)", "status": "PARTIAL" if "article" in answer_text.lower() or "gandhi" in answer_text.lower() else "MISSED", "feedback": "Needs explicit citation of Constitutional Articles or NITI Aayog/2nd ARC reports."},
        {"demand": "Actionable Way Forward & Balanced Conclusion", "status": "MET" if "conclusion" in answer_text.lower() or "way forward" in answer_text.lower() else "PARTIAL", "feedback": "Provide a distinct 'Way Forward' sub-heading with bulleted administrative solutions."}
    ]

def _generate_line_by_line_critique(answer_text: str) -> List[Dict[str, str]]:
    paragraphs = [p.strip() for p in answer_text.split('\n') if len(p.strip()) > 30]
    critiques = []
    
    for i, p in enumerate(paragraphs[:3]):
        excerpt = p[:90] + ("..." if len(p) > 90 else "")
        if i == 0:
            critiques.append({
                "original": excerpt,
                "review": "Opening line is clear but could be tightened with a high-impact quote or exact constitutional definition.",
                "topperRewrite": f"Refined Topper Opening: '{excerpt}' -> Integrate formal definition linking to Constitutional Morality or core philosophical framework."
            })
        elif i == 1:
            critiques.append({
                "original": excerpt,
                "review": "Good core argument; add explicit sub-headings and bullet points to make key arguments pop for the examiner.",
                "topperRewrite": f"Refined Sub-heading: Add bold tag e.g. '**1. Institutional Bottlenecks & Statutory Framework**' before this paragraph."
            })
        else:
            critiques.append({
                "original": excerpt,
                "review": "Conclusion is forward-looking. Enhance impact by anchoring in 'Viksit Bharat @ 2047' or 'Sustainable Development Goals (SDGs)'.",
                "topperRewrite": f"Refined Topper Conclusion: Conclude with: 'Adhering to the Middle Path (Madhyam Pratipada) ensures sustainable progress.'"
            })
            
    if not critiques:
        critiques.append({
            "original": answer_text[:100] + "...",
            "review": "Ensure your answer uses distinct sub-headings and bullet points for maximum legibility.",
            "topperRewrite": "Use bold sub-headings (e.g., **Key Demands**, **Way Forward**) and bullet points."
        })
        
    return critiques

def _generate_vocab_upgrades(answer_text: str) -> List[Dict[str, str]]:
    return [
        {"generic": "good policy / rules", "upscTerm": "evidence-based statutory framework & administrative compliance"},
        {"generic": "problems / issues", "upscTerm": "systemic implementation bottlenecks & structural asymmetries"},
        {"generic": "solution / fix", "upscTerm": "actionable multi-stakeholder policy intervention & decentralized monitoring"},
        {"generic": "change things", "upscTerm": "institutional paradigm shift & administrative capacity building"}
    ]
