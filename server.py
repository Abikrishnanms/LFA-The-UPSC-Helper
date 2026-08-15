import os
import json
import mimetypes
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

# Import AI Engine Orchestrator
from engine.orchestrator import run_question_analysis, improve_model_answer
from engine.quality_evaluator import evaluate_answer_quality

PORT = int(os.environ.get("PORT", 8000))
PUBLIC_DIR = os.path.join(os.path.dirname(__file__), "public")

class LFARequestHandler(BaseHTTPRequestHandler):
    
    def log_message(self, format, *args):
        print(f"[LFA Server] {self.command} {self.path} -> {args[0] if args else ''}")

    def send_json(self, data, status=200):
        body = json.dumps(data, indent=2).encode('utf-8')
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        if path == "/api/health":
            self.send_json({
                "status": "healthy",
                "service": "LFA — The UPSC Helper AI Engine",
                "version": "3.0.0-production",
                "deployment": "ready"
            })
            return

        if path == "/api/test-questions":
            questions_file = os.path.join(os.path.dirname(__file__), "test_questions.txt")
            questions = []
            if os.path.exists(questions_file):
                with open(questions_file, "r", encoding="utf-8") as f:
                    content = f.read()
                    for line in content.split("\n"):
                        line = line.strip()
                        if line and line[0].isdigit() and "." in line:
                            q_text = line.split(".", 1)[1].strip()
                            questions.append(q_text)
            self.send_json({"questions": questions})
            return

        if path == "/api/pyq":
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
            self.send_json({"pyqs": sample_pyqs})
            return

        if path == "/api/thinkers":
            thinkers = [
                {"name": "Socrates", "domain": "Philosophy", "quote": "Know thyself.", "application": "Foundational introspection and critical inquiry in essays."},
                {"name": "Gautama Buddha", "domain": "Ethics & Philosophy", "quote": "Madhyam Pratipada (The Middle Path).", "application": "Balancing economic development with ecological sufficiency."},
                {"name": "Mahatma Gandhi", "domain": "Economy & Ethics", "quote": "The earth provides enough to satisfy every man's needs, but not every man's greed.", "application": "Sustainable growth and trusteeship."},
                {"name": "G.W.F. Hegel", "domain": "Philosophy", "quote": "What is rational is real; and what is real is rational.", "application": "Dialectical unfolding of constitutional freedom."},
                {"name": "Viktor Frankl", "domain": "Psychology & Ethics", "quote": "Between stimulus and response there is a space. In that space is our power to choose our response.", "application": "Emotional intelligence and public service composure."},
                {"name": "Dr. B.R. Ambedkar", "domain": "Polity & Governance", "quote": "Constitutional Morality is not a natural sentiment. It has to be cultivated.", "application": "Democratic governance and civil rights."},
                {"name": "Carl Jung", "domain": "Psychology", "quote": "Everything that irritates us about others can lead us to an understanding of ourselves.", "application": "Psychological projection and self-awareness."}
            ]
            self.send_json({"thinkers": thinkers})
            return

        if path == "/api/concepts":
            concepts = [
                {"title": "Basic Structure Doctrine", "paper": "GS-II", "description": "Landmark principle from Kesavananda Bharati (1973) establishing that Parliament cannot alter the essential features of the Indian Constitution.", "keyArticles": "Art 368, Art 13"},
                {"title": "2nd ARC 4th Report", "paper": "GS-IV", "description": "Comprehensive blueprint for Ethics in Governance, anti-corruption frameworks, and citizen charter benchmarks.", "keyArticles": "Prevention of Corruption Act"},
                {"title": "Cooperative & Competitive Federalism", "paper": "GS-II", "description": "Framework promoted by NITI Aayog balancing joint centre-state policy execution with healthy state performance rankings.", "keyArticles": "Art 246, Art 280, 7th Schedule"},
                {"title": "Easterlin Paradox", "paper": "GS-III", "description": "Economic concept showing that beyond basic security, higher GDP per capita does not linearly increase human happiness.", "keyArticles": "Beyond GDP Metrics"}
            ]
            self.send_json({"concepts": concepts})
            return

        # Serve Static Files
        if path == "/":
            file_path = os.path.join(PUBLIC_DIR, "index.html")
        else:
            file_path = os.path.join(PUBLIC_DIR, path.lstrip("/"))

        if os.path.exists(file_path) and os.path.isfile(file_path):
            mime_type, _ = mimetypes.guess_type(file_path)
            if not mime_type:
                mime_type = "application/octet-stream"
            
            with open(file_path, "rb") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-Type", mime_type)
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        else:
            fallback_index = os.path.join(PUBLIC_DIR, "index.html")
            if os.path.exists(fallback_index):
                with open(fallback_index, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_json({"error": "File not found"}, 404)

    def do_POST(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)

        try:
            payload = json.loads(post_data.decode('utf-8'))
        except Exception:
            self.send_json({"error": "Invalid JSON body"}, 400)
            return

        if path == "/api/analyze":
            question_text = payload.get("questionText", "").strip()
            if not question_text:
                self.send_json({"error": "questionText is required"}, 400)
                return

            try:
                result = run_question_analysis(question_text)
                self.send_json(result)
            except Exception as e:
                print(f"[LFA Server Error] Analysis failed: {e}")
                self.send_json({"error": str(e)}, 500)
            return

        if path == "/api/improve-answer":
            question_text = payload.get("questionText", "")
            current_answer = payload.get("currentAnswer", "")
            instruction = payload.get("instruction", "")
            mode = payload.get("mode", "ESSAY")

            try:
                improved = improve_model_answer(question_text, current_answer, instruction, mode)
                self.send_json(improved)
            except Exception as e:
                print(f"[LFA Server Error] Answer improvement failed: {e}")
                self.send_json({"error": str(e)}, 500)
            return

        if path == "/api/evaluate-user-answer":
            question_text = payload.get("questionText", "")
            user_answer = payload.get("userAnswer", "")
            if not user_answer:
                self.send_json({"error": "userAnswer is required"}, 400)
                return

            eval_result = evaluate_answer_quality(question_text, "ESSAY" if len(user_answer.split()) > 400 else "GS_MAINS", user_answer)
            self.send_json({"evaluation": eval_result})
            return

        self.send_json({"error": "Route not found"}, 404)

def run_server():
    # Bind to 0.0.0.0 for Cloud Deployment (Render, Railway, Heroku, Docker)
    server_address = ('0.0.0.0', PORT)
    httpd = HTTPServer(server_address, LFARequestHandler)
    print(f"==================================================")
    print(f"LFA — The UPSC Helper Production Server v3.0 Active!")
    print(f"Host: 0.0.0.0 | Port: {PORT}")
    print(f"==================================================")
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()
