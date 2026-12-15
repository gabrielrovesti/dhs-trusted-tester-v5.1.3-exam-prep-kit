#!/usr/bin/env python3
import json
import os

def run_quiz():
    quiz_file = os.path.join(os.path.dirname(__file__), "quiz-data.json")
    if not os.path.exists(quiz_file):
        print("Error: quiz-data.json not found.")
        return

    with open(quiz_file, "r", encoding="utf-8") as f:
        questions = json.load(f)

    print("==================================================")
    print("  DHS Trusted Tester v5.1.3 Interactive CLI Quiz  ")
    print("  Target Passing Score: 85%")
    print("==================================================\n")

    score = 0
    total = len(questions)

    for idx, q in enumerate(questions, start=1):
        print(f"--- Question {idx} of {total} [Test ID: {q['id']}] ---")
        print(q['question'])
        print()
        for opt in q['options']:
            print(f"  {opt}")
        print()
        
        user_choice = input("Your answer (a, b, c, d, or e): ").strip().lower()
        mapping = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4}
        selected = mapping.get(user_choice, -1)

        if selected == q['answer']:
            print("\n✅ CORRECT!")
            score += 1
        else:
            correct_letter = chr(97 + q['answer'])
            print(f"\n❌ INCORRECT. Correct answer is ({correct_letter}).")
        
        print(f"💡 Rationale: {q['explanation']}\n")
        print("-" * 50)

    percentage = (score / total) * 100
    print(f"\nFINAL RESULT: {score}/{total} ({percentage:.1f}%)")
    if percentage >= 85.0:
        print("🎉 CONGRATULATIONS! You passed the assessment threshold (>= 85%).")
    else:
        print("⚠️ RESULT BELOW 85%. Review the Edge Cases guide and retry.")

if __name__ == "__main__":
    run_quiz()
