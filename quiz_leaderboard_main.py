from quiz_participant_class import QuizParticipant
from quiz_utils import rank_participants, export_results, visualize_leaderboard
from quiz_loader import *

def main():

    questions = load_questions('Python_MCQ_Questions.csv')

    num_participants = int(input("How many participants will play the quiz? "))
    participants = []

    for i in range (num_participants):
        name = input(f"Enter the name for participant {i + 1}: ")
        participants.append(QuizParticipant(name))

    for p in participants:
        print(f"\n--- {p.name}'s turn ---")
        run_quiz(p, questions)


    # ranked = rank_participants(participants)
    #
    # export_results(ranked)
    #
    # visualize_leaderboard(ranked)

    participants = rank_participants(participants)
    export_results(participants)
    visualize_leaderboard(participants)

if __name__ == '__main__':
    main()



