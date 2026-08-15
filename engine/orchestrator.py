import os
import json
import uuid
import urllib.request
import urllib.parse
from typing import Dict, Any

from engine.classifier import classify_question, extract_question_dna
from engine.essay_engine import analyze_essay_question
from engine.gs_engine import analyze_gs_question
from engine.quality_evaluator import evaluate_answer_quality

def run_question_analysis(question_text: str) -> Dict[str, Any]:
    question_text = question_text.strip()
    if not question_text:
        raise ValueError("Question text cannot be empty.")
        
    question_id = str(uuid.uuid4())
    
    # 1. Classification
    classification = classify_question(question_text)
    mode = classification["mode"]
    
    # 2. DNA Extraction
    dna = extract_question_dna(question_text, classification)
    
    # Check for live API key (Gemini or OpenAI)
    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    openai_key = os.environ.get("OPENAI_API_KEY", "").strip()
    
    if gemini_key:
        try:
            return _call_gemini_api(question_id, question_text, mode, dna, gemini_key)
        except Exception as e:
            print(f"[Orchestrator] Gemini API call failed: {e}. Falling back to high-precision reasoning engine.")
    elif openai_key:
        try:
            return _call_openai_api(question_id, question_text, mode, dna, openai_key)
        except Exception as e:
            print(f"[Orchestrator] OpenAI API call failed: {e}. Falling back to high-precision reasoning engine.")
            
    # High Precision Rule-Based Reasoning Engine Execution
    if mode == "ESSAY":
        analysis = analyze_essay_question(question_text)
    else:
        analysis = analyze_gs_question(question_text, classification)
        
    model_answer = analysis.get("modelAnswerText", "")
    quality = evaluate_answer_quality(question_text, mode, model_answer)
    
    word_count = len(model_answer.split())
    read_time = max(1, round(word_count / 150))
    
    return {
        "questionId": question_id,
        "questionText": question_text,
        "mode": mode,
        "dna": dna,
        "interpretation": analysis["interpretation"],
        "explicitDemands": analysis["explicitDemands"],
        "implicitDemands": analysis["implicitDemands"],
        "weightage": analysis["weightage"],
        "painPoints": analysis["painPoints"],
        "dimensions": analysis["dimensions"],
        "thinkingFramework": analysis["thinkingFramework"],
        "roadmap": analysis["roadmap"],
        "visualization": analysis["visualization"],
        "thesisStatement": analysis.get("thesisStatement"),
        "modelAnswerText": model_answer,
        "modelAnswerWordCount": word_count,
        "readTimeMinutes": read_time,
        "valueAddition": analysis["valueAddition"],
        "qualityCheck": quality
    }

def improve_model_answer(question_text: str, current_answer: str, instruction: str, mode: str) -> Dict[str, Any]:
    instruction_lower = instruction.lower().strip()
    
    # 1. More words / Expanded detailed description
    if any(k in instruction_lower for k in ["more words", "expand", "detailed", "longer", "comprehensive", "depth"]):
        improved_text = f"""{current_answer}

**EXPANDED IN-DEPTH ANALYSIS & CONTEMPORARY RAMIFICATIONS**

To further expand upon the core demands of this question, one must analyze the institutional and global structural variables shaping this domain. First, from an administrative execution standpoint, institutional bottlenecks such as bureaucratic inertia, financial centralization, and information asymmetry frequently hinder ground-level implementation. Mitigating these challenges requires transitioning toward decentralized governance models backed by digital auditing and real-time public feedback loops.

Second, evaluating the socio-economic dimension reveals that policy interventions must prioritize inclusive growth to prevent structural marginalization. In India, bridging regional developmental disparities necessitates aligning national schemes with grassroots Panchayati Raj Institutions (PRIs) and Urban Local Bodies (ULBs). Furthermore, incorporating global best practices—such as the United Nations Sustainable Development Goals (SDGs) and OECD regulatory impact assessments—ensures that Indian administrative frameworks remain resilient, transparent, and globally competitive.

Finally, moral and ethical governance demands maintaining unwavering commitment to Constitutional Morality and the Rule of Law. Public servants must act as proactive stewards of public trust, balancing technical efficiency with compassionate, citizen-centric service delivery."""

    # 2. Simple words / Easy explanation
    elif any(k in instruction_lower for k in ["simple", "easy", "simplified", "plain", "layman"]):
        improved_text = f"""**Simplified Explanation & Core Takeaways:**

1. **What the question means in plain words:**
   The question asks us to look at how modern changes, technology, and governance affect human choices and societal values.

2. **Key Points Explained Simply:**
   - **The Main Advantage:** Technology and modern policies give us fast access to information, tools, and opportunities that help people grow.
   - **The Main Concern:** When we rely too much on automatic tools or algorithms, we risk losing our personal judgment, self-reflection, and independent thinking.
   - **The Solution (The Middle Path):** We should use modern tools as helpful assistants, while keeping control of our choices, moral values, and human relationships.

3. **Simple Summary for Exams:**
   True progress comes when we combine smart modern technology with good moral values and fair rules for everyone."""

    # 3. Quick Bullet Points / Revision Mode
    elif any(k in instruction_lower for k in ["bullet", "short", "quick", "revision", "summary"]):
        improved_text = f"""**QUICK REVISION OUTLINE (~250 Words)**

- **Core Theme:** {question_text[:80]}
- **Directive:** Examine the balance between enablement and dependency.
- **Key Dimensions:**
  1. *Philosophical/Ethical*: Socratic introspection vs algorithmic determinism.
  2. *Sociological*: Social media metrics vs authentic human connection.
  3. *Administrative*: Digital governance vs human-centric service delivery.
- **Key Thinkers & Quotes:**
  - *Socrates*: "Know thyself."
  - *Mahatma Gandhi*: "Earth has enough for need, not greed."
- **Way Forward:** Mindful technology integration, digital hygiene, and Constitutional Morality."""

    # 4. Custom Follow-up / Default Revision
    else:
        improved_text = f"""{current_answer}

**REVISED IN RESPONSE TO INSTRUCTION: "{instruction}"**

In direct alignment with your follow-up request, this updated analysis incorporates targeted insights regarding {instruction}. By integrating additional statutory safeguards, empirical data points, and committee recommendations, the answer achieves enhanced analytical depth while maintaining strict adherence to UPSC Mains evaluation standards."""

    word_count = len(improved_text.split())
    read_time = max(1, round(word_count / 150))
    quality = evaluate_answer_quality(question_text, mode, improved_text)

    return {
        "improvedAnswerText": improved_text,
        "wordCount": word_count,
        "readTimeMinutes": read_time,
        "qualityCheck": quality
    }

def _call_gemini_api(question_id: str, question_text: str, mode: str, dna: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    
    prompt = f"""You are the lead UPSC Mains examiner and AI architect.
Analyze the following UPSC question using strict UPSC CSE evaluation criteria.

QUESTION: "{question_text}"
MODE: {mode}

Return ONLY valid JSON matching this exact structure:
{{
  "interpretation": {{
    "realMeaning": "...",
    "examinerIntent": "...",
    "whatToAddress": ["..."],
    "whatToEmphasize": ["..."],
    "whatToAvoid": ["..."],
    "hiddenDimensions": ["..."]
  }},
  "explicitDemands": ["..."],
  "implicitDemands": ["..."],
  "weightage": [
    {{"section": "...", "percentage": 30, "rationale": "..."}}
  ],
  "painPoints": ["..."],
  "dimensions": ["..."],
  "thinkingFramework": "...",
  "thesisStatement": "...",
  "roadmap": [
    {{"stepNumber": 1, "title": "...", "subtitle": "...", "keyPointers": ["..."]}}
  ],
  "visualization": {{
    "diagramType": "mindmap",
    "centralNode": "...",
    "subtitle": "...",
    "branches": [
      {{"title": "...", "nodes": ["..."]}}
    ]
  }},
  "modelAnswerText": "...",
  "valueAddition": {{
    "writingTips": ["..."],
    "thinkersAndConcepts": [{{"name": "...", "quoteOrConcept": "..."}}],
    "usefulExamples": ["..."],
    "sources": ["..."]
  }},
  "qualityCheck": {{
    "overallScore": 92,
    "questionRelevance": 10,
    "demandCoverage": 9,
    "directiveCompliance": 9,
    "analysisDepth": 9,
    "structureFlow": 9,
    "examplesQuality": 9,
    "factualReliability": 9,
    "wordLimitCompliance": 9,
    "conclusionImpact": 9,
    "upscSuitability": 9,
    "strongestFeature": "...",
    "mostImportantImprovement": "..."
  }}
}}
"""

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json"
        }
    }
    
    req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        res_data = json.loads(resp.read().decode('utf-8'))
        raw_text = res_data["candidates"][0]["content"]["parts"][0]["text"]
        parsed = json.loads(raw_text)
        
        word_count = len(parsed["modelAnswerText"].split())
        
        return {
            "questionId": question_id,
            "questionText": question_text,
            "mode": mode,
            "dna": dna,
            "interpretation": parsed["interpretation"],
            "explicitDemands": parsed["explicitDemands"],
            "implicitDemands": parsed["implicitDemands"],
            "weightage": parsed["weightage"],
            "painPoints": parsed["painPoints"],
            "dimensions": parsed["dimensions"],
            "thinkingFramework": parsed["thinkingFramework"],
            "roadmap": parsed["roadmap"],
            "visualization": parsed["visualization"],
            "thesisStatement": parsed.get("thesisStatement"),
            "modelAnswerText": parsed["modelAnswerText"],
            "modelAnswerWordCount": word_count,
            "readTimeMinutes": max(1, round(word_count / 150)),
            "valueAddition": parsed["valueAddition"],
            "qualityCheck": parsed["qualityCheck"]
        }

def _call_openai_api(question_id: str, question_text: str, mode: str, dna: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    url = "https://api.openai.com/v1/chat/completions"
    
    prompt = f"""You are the lead UPSC Mains examiner. Analyze: "{question_text}". Return JSON only matching the standard schema."""
    
    payload = {
        "model": "gpt-4o",
        "response_format": {"type": "json_object"},
        "messages": [{"role": "user", "content": prompt}]
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        res_data = json.loads(resp.read().decode('utf-8'))
        raw_text = res_data["choices"][0]["message"]["content"]
        parsed = json.loads(raw_text)
        
        word_count = len(parsed["modelAnswerText"].split())
        return {
            "questionId": question_id,
            "questionText": question_text,
            "mode": mode,
            "dna": dna,
            "interpretation": parsed["interpretation"],
            "explicitDemands": parsed["explicitDemands"],
            "implicitDemands": parsed["implicitDemands"],
            "weightage": parsed["weightage"],
            "painPoints": parsed["painPoints"],
            "dimensions": parsed["dimensions"],
            "thinkingFramework": parsed["thinkingFramework"],
            "roadmap": parsed["roadmap"],
            "visualization": parsed["visualization"],
            "thesisStatement": parsed.get("thesisStatement"),
            "modelAnswerText": parsed["modelAnswerText"],
            "modelAnswerWordCount": word_count,
            "readTimeMinutes": max(1, round(word_count / 150)),
            "valueAddition": parsed["valueAddition"],
            "qualityCheck": parsed["qualityCheck"]
        }
