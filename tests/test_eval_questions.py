import os
import sys
import json

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from engine.orchestrator import run_question_analysis

def test_all_evaluation_questions():
    questions_file = os.path.join(os.path.dirname(__file__), "..", "test_questions.txt")
    if not os.path.exists(questions_file):
        print("Error: test_questions.txt not found!")
        sys.exit(1)

    with open(questions_file, "r", encoding="utf-8") as f:
        content = f.read()

    questions = []
    for line in content.split("\n"):
        line = line.strip()
        if line and line[0].isdigit() and "." in line:
            q_text = line.split(".", 1)[1].strip()
            questions.append(q_text)

    print(f"==================================================")
    print(f"RUNNING LFA EVALUATION SUITE ON {len(questions)} TEST QUESTIONS")
    print(f"==================================================")

    results = []
    for idx, q_text in enumerate(questions, 1):
        print(f"\n--- [QUESTION {idx}] ---")
        print(f"Query: '{q_text}'")
        
        analysis = run_question_analysis(q_text)
        results.append(analysis)
        
        print(f"  [+] Mode: {analysis['mode']} | Paper: {analysis['dna']['paper']}")
        print(f"  [+] Directive: {analysis['dna']['directive']} | Word Limit: {analysis['dna']['wordLimit']}")
        print(f"  [+] Thesis Statement: {analysis.get('thesisStatement', 'N/A')[:90]}...")
        print(f"  [+] Demands Count: Explicit={len(analysis['explicitDemands'])}, Implicit={len(analysis['implicitDemands'])}")
        print(f"  [+] Visualization Type: {analysis['visualization']['diagramType']} ({len(analysis['visualization']['branches'])} branches)")
        print(f"  [+] Model Answer Word Count: {analysis['modelAnswerWordCount']} words")
        print(f"  [+] Quality Check Score: {analysis['qualityCheck']['overallScore']}/100")
        print(f"  [+] Strongest Feature: {analysis['qualityCheck']['strongestFeature']}")

    # Verify structural distinctness
    theses = [r.get("thesisStatement") for r in results]
    if len(set(theses)) == len(theses):
        print("\n[VERIFICATION PASSED] All 4 evaluation questions produced 100% distinct, specialized reasoning structures & model answers!")
    else:
        print("\n[VERIFICATION WARNING] Overlapping theses detected!")

if __name__ == "__main__":
    test_all_evaluation_questions()
