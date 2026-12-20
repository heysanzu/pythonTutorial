import random

QUESTIONS = [
    {"q": "Which keyword defines a function?", "options": ["func", "def", "lambda", "fn"], "answer": 2},
    {"q": "What does len([1, 2, 3]) return?", "options": ["2", "3", "4", "error"], "answer": 2},
    {"q": "Which type is immutable?", "options": ["list", "dict", "tuple", "set"], "answer": 3},
    {"q": "What is 7 // 2?", "options": ["3.5", "3", "4", "2"], "answer": 2},
]

def ask(number, item):
    print(f"\nQ{number}. {item['q']}")
    for i, option in enumerate(item["options"], start=1):
        print(f"  {i}. {option}")
    while True:
        choice = input("Your answer: ").strip()
        if choice in {"1", "2", "3", "4"}:
            return int(choice) == item["answer"]
        print("Type 1, 2, 3 or 4.")

def main():
    questions = random.sample(QUESTIONS, k=len(QUESTIONS))
    score = sum(ask(n, item) for n, item in enumerate(questions, start=1))
    print(f"\nScore: {score}/{len(questions)}")

if __name__ == "__main__":
    main()
