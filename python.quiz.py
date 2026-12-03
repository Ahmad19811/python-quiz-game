
print("==========================")
print("       PYTHON QUIZ")
print("==========================")

questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit",
                    "B. Computer Personal Unit",
                    "C. Central Program Utility"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python",
                    "B. HTML",
                    "C. C++"],
        "answer": "B"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["A. Read Access Memory",
                    "B. Random Access Memory",
                    "C. Run All Memory"],
        "answer": "B"
    },
    {
        "question": "Which company created Windows?",
        "options": ["A. Apple",
                    "B. Google",
                    "C. Microsoft"],
        "answer": "C"
    },
    {
        "question": "What does IP stand for?",
        "options": ["A. Internet Protocol",
                    "B. Internal Program",
                    "C. Internet Provider"],
        "answer": "A"
        },
    {
        "question": "What does DNS stand for?",
        "options": ["A. Domain Name System",
                    "B. Digital Network Service",
                    "C. Data Network Security"],
        "answer": "A"
    {
        "question": "What does HTTP stand for?",
        "options": [
            "A. Hyper Text Transfer Protocol",
            "B. High Transfer Text Program",
            "C. Hyper Tool Transfer Process"
        ],
        "answer": "A"
    }

]

score = 0

for i, q in enumerate(questions, 1):
    print(f"\nQuestion {i}: {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Your answer (A/B/C): ").strip().upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect! The answer was {q['answer']}.")

print("\n==========================")
print("        QUIZ RESULTS")
print("==========================")
print(f"Your score: {score}/{len(questions)}")
print(f"Percentage: {score / len(questions) * 100:.0f}%")

if score == len(questions):
    print("Perfect score! Excellent work!")
elif score >= 3:
    print("Good job!")
else:
    print("Keep practicing!")

print("==========================")
