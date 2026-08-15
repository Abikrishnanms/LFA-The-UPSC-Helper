import os
import sys
import json
from urllib.parse import parse_qs

# Ensure root directory is in sys.path so engine modules can be imported by Vercel
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from engine.orchestrator import run_question_analysis, improve_model_answer
from engine.quality_evaluator import evaluate_answer_quality

def app(environ, start_response):
    path = environ.get('PATH_INFO', '')
    method = environ.get('REQUEST_METHOD', 'GET')

    if method == 'OPTIONS':
        start_response('200 OK', [
            ('Access-Control-Allow-Origin', '*'),
            ('Access-Control-Allow-Methods', 'GET, POST, OPTIONS'),
            ('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        ])
        return [b'']

    headers = [
        ('Content-Type', 'application/json'),
        ('Access-Control-Allow-Origin', '*'),
        ('Access-Control-Allow-Headers', 'Content-Type, Authorization')
    ]

    if path.endswith('/api/health') or path.endswith('/health'):
        start_response('200 OK', headers)
        return [json.dumps({
            "status": "healthy",
            "service": "LFA — The UPSC Helper Vercel Serverless AI Engine",
            "version": "3.5.0-vercel",
            "deployment": "ready"
        }).encode('utf-8')]

    if path.endswith('/api/test-questions') or path.endswith('/test-questions'):
        questions_file = os.path.join(os.path.dirname(__file__), "..", "test_questions.txt")
        questions = []
        if os.path.exists(questions_file):
            with open(questions_file, "r", encoding="utf-8") as f:
                content = f.read()
                for line in content.split("\n"):
                    line = line.strip()
                    if line and line[0].isdigit() and "." in line:
                        q_text = line.split(".", 1)[1].strip()
                        questions.append(q_text)
        start_response('200 OK', headers)
        return [json.dumps({"questions": questions}).encode('utf-8')]

    if path.endswith('/api/pyq') or path.endswith('/pyq'):
        sample_pyqs = [
            {"id": "pyq-1", "year": 2024, "paper": "Essay", "question": "The process of self-discovery has now been technologically outsourced.", "topic": "Philosophy & Tech", "difficulty": "High"},
            {"id": "pyq-2", "year": 2024, "paper": "Essay", "question": "Your perception of me is a reflection of you; my reaction to you is an awareness of me.", "topic": "Ethics & Psychology", "difficulty": "High"},
            {"id": "pyq-3", "year": 2023, "paper": "Essay", "question": "Philosophy of wantlessness is Utopian, while materialism is a chimera.", "topic": "Economic Philosophy", "difficulty": "High"},
            {"id": "pyq-4", "year": 2023, "paper": "Essay", "question": "The real is rational and the rational is real.", "topic": "Philosophical Idealism", "difficulty": "High"},
            {"id": "pyq-5", "year": 2024, "paper": "GS-II", "question": "Discuss the relevance of the Basic Structure Doctrine in preserving constitutional democracy in India.", "topic": "Polity & Constitution", "difficulty": "Medium-High"},
            {"id": "pyq-6", "year": 2023, "paper": "GS-III", "question": "Evaluate the impact of Climate Change on Indian Agriculture and suggest adaptation strategies.", "topic": "Environment & Agri", "difficulty": "Medium"},
            {"id": "pyq-7", "year": 2024, "paper": "GS-IV", "question": "Explain the Nolan Principles of Public Life and their application in civil service integrity.", "topic": "Ethics & Probity", "difficulty": "Medium"},
            {"id": "pyq-8", "year": 2022, "paper": "GS-I", "question": "Assess the contribution of the Bhakti movement towards cultural integration in medieval India.", "topic": "History & Culture", "difficulty": "Medium"}
        ]
        start_response('200 OK', headers)
        return [json.dumps({"pyqs": sample_pyqs}).encode('utf-8')]

    if path.endswith('/api/thinkers') or path.endswith('/thinkers'):
        thinkers = [
            {"name": "Socrates", "domain": "Philosophy", "quote": "Know thyself.", "application": "Foundational introspection and critical inquiry in essays."},
            {"name": "Gautama Buddha", "domain": "Ethics & Philosophy", "quote": "Madhyam Pratipada (The Middle Path).", "application": "Balancing economic development with ecological sufficiency."},
            {"name": "Mahatma Gandhi", "domain": "Economy & Ethics", "quote": "The earth provides enough to satisfy every man's needs, but not every man's greed.", "application": "Sustainable growth and trusteeship."},
            {"name": "G.W.F. Hegel", "domain": "Philosophy", "quote": "What is rational is real; and what is real is rational.", "application": "Dialectical unfolding of constitutional freedom."},
            {"name": "Viktor Frankl", "domain": "Psychology & Ethics", "quote": "Between stimulus and response there is a space. In that space is our power to choose our response.", "application": "Emotional intelligence and public service composure."},
            {"name": "Dr. B.R. Ambedkar", "domain": "Polity & Governance", "quote": "Constitutional Morality is not a natural sentiment. It has to be cultivated.", "application": "Democratic governance and civil rights."},
            {"name": "Carl Jung", "domain": "Psychology", "quote": "Everything that irritates us about others can lead us to an understanding of ourselves.", "application": "Psychological projection and self-awareness."}
        ]
        start_response('200 OK', headers)
        return [json.dumps({"thinkers": thinkers}).encode('utf-8')]

    if path.endswith('/api/concepts') or path.endswith('/concepts'):
        concepts = [
            {"title": "Basic Structure Doctrine", "paper": "GS-II", "description": "Landmark principle from Kesavananda Bharati (1973) establishing that Parliament cannot alter the essential features of the Indian Constitution.", "keyArticles": "Art 368, Art 13"},
            {"title": "2nd ARC 4th Report", "paper": "GS-IV", "description": "Comprehensive blueprint for Ethics in Governance, anti-corruption frameworks, and citizen charter benchmarks.", "keyArticles": "Prevention of Corruption Act"},
            {"title": "Cooperative & Competitive Federalism", "paper": "GS-II", "description": "Framework promoted by NITI Aayog balancing joint centre-state policy execution with healthy state performance rankings.", "keyArticles": "Art 246, Art 280, 7th Schedule"},
            {"title": "Easterlin Paradox", "paper": "GS-III", "description": "Economic concept showing that beyond basic security, higher GDP per capita does not linearly increase human happiness.", "keyArticles": "Beyond GDP Metrics"}
        ]
        start_response('200 OK', headers)
        return [json.dumps({"concepts": concepts}).encode('utf-8')]

    if method == 'POST':
        try:
            content_length = int(environ.get('CONTENT_LENGTH', 0))
            body_bytes = environ['wsgi.input'].read(content_length)
            payload = json.loads(body_bytes.decode('utf-8'))
        except Exception:
            start_response('400 Bad Request', headers)
            return [json.dumps({"error": "Invalid JSON body"}).encode('utf-8')]

        if path.endswith('/api/analyze') or path.endswith('/analyze'):
            question_text = payload.get("questionText", "").strip()
            if not question_text:
                start_response('400 Bad Request', headers)
                return [json.dumps({"error": "questionText is required"}).encode('utf-8')]
            try:
                result = run_question_analysis(question_text)
                start_response('200 OK', headers)
                return [json.dumps(result).encode('utf-8')]
            except Exception as e:
                start_response('500 Internal Server Error', headers)
                return [json.dumps({"error": str(e)}).encode('utf-8')]

        if path.endswith('/api/improve-answer') or path.endswith('/improve-answer'):
            question_text = payload.get("questionText", "")
            current_answer = payload.get("currentAnswer", "")
            instruction = payload.get("instruction", "")
            mode = payload.get("mode", "ESSAY")
            try:
                improved = improve_model_answer(question_text, current_answer, instruction, mode)
                start_response('200 OK', headers)
                return [json.dumps(improved).encode('utf-8')]
            except Exception as e:
                start_response('500 Internal Server Error', headers)
                return [json.dumps({"error": str(e)}).encode('utf-8')]

        if path.endswith('/api/evaluate-user-answer') or path.endswith('/evaluate-user-answer'):
            question_text = payload.get("questionText", "")
            user_answer = payload.get("userAnswer", "")
            if not user_answer:
                start_response('400 Bad Request', headers)
                return [json.dumps({"error": "userAnswer is required"}).encode('utf-8')]
            eval_result = evaluate_answer_quality(question_text, "ESSAY" if len(user_answer.split()) > 400 else "GS_MAINS", user_answer)
            start_response('200 OK', headers)
            return [json.dumps({"evaluation": eval_result}).encode('utf-8')]

    start_response('404 Not Found', headers)
    return [json.dumps({"error": "Route not found"}).encode('utf-8')]

# Export handler for Vercel Serverless Function
handler = app
