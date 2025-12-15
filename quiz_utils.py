import csv, json
import matplotlib.pyplot as plt

def validate_input(func):
    def wrapper(*args, **kwargs):
        participants = args[0]
        names = [p.name for p in participants]
        if len(names) != len(set(names)):
            raise ValueError("Duplicate participant names found!!")
        return func(*args, **kwargs)
    return wrapper

@validate_input
def rank_participants(participants):
    participants.sort(key=lambda p: p.correct_count,reverse=True )
    for i, p in enumerate(participants, start=1):
        p.rank = i
    return participants

def export_results(participants, csv_file="quiz_results.csv", json_file="leaderboard_summary.json"):
    with open(csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Name', 'Score', 'Rank'])
        for p in participants:
            writer.writerow([p.name, p.score, p.rank])

    summary = [{"name": p.name, "score": f"{p.correct_count}/{p.total_questions}", "rank": p.rank} for p in participants]
    with open(json_file, 'w') as f:
        json.dump(summary, f, indent=4)


def visualize_leaderboard(participants):
    names = [p.name for p in participants]
    scores = [p.correct_count for p in participants]

    plt.barh(names, scores, color='skyblue')
    plt.xlabel('Score')
    plt.ylabel('Participant')
    plt.title('Quiz Leaderboard')
    plt.gca().invert_yaxis()

    plt.xlim(0, 20)
    plt.xticks(range(0, 21, 1))
    plt.show()



