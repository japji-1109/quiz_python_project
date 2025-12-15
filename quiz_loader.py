import csv

def load_questions(csv_file):
    questions = []
    with open(csv_file, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            question = {
                'id': row['id'],
                'text': row['question'],
                'options': {
                    'A': row['optionA'],
                    'B': row['optionB'],
                    'C': row['optionC'],
                    'D': row['optionD'],
                },
                'correct': row['correct_option'],
                "difficulty": row["difficulty"],
                "topic": row["topic"]
            }
            questions.append(question)
    return questions

def run_quiz(participant, questions):
    answers = []
    for q in questions:
        print(f"\nQ{q['id']}: {q['text']}")
        for key, value in q["options"].items():
            print(f"{key}. {value}")
        while True:
            ans = input('Your answer (A, B, C, D): ').strip().upper()
            if ans in ['A', 'B', 'C', 'D']:
                answers.append(ans)
                break
            else:
                print("Invalid input. Please enter A, B, C, or D")


    participant.score_quiz(answers, [q["correct"] for q in questions])


