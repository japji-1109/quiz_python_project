class QuizParticipant:
    def __init__(self, name, score=0, rank=None):
        self.name = name
        self.score = score
        self.rank = rank
        self.correct_count = 0
        self.total_questions = 0

    def score_quiz(self, answers, correct_answers):
        self.correct_count = 0
        self.total_questions = len(correct_answers)
        for i in range(min(len(answers), len(correct_answers))):
            if answers[i] == correct_answers[i]:
                self.correct_count += 1

        self.score = f"{self.correct_count}/{self.total_questions}"

# num_participants = int(input("How many participants do you have to play the quiz?"))
#
# participants = []
#
# for i in range(num_participants):
#     name = input(f"Enter the name for participant {i+1}: ")
#     participants.append(QuizParticipant(name))