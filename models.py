
import json


# CLASS 1: QUESTION

class Question:

    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, user_answer):

        user_answer = user_answer.strip().lower()

        if self.choices:

            for choice in self.choices:
                letter, option = choice.split(")", 1)

                if user_answer == letter.strip().lower():
                    return option.strip().lower() == self.answer.lower()

            return False

        return user_answer == self.answer.strip().lower()


# CLASS 2: DECK

class Deck:

    def __init__(self, name, questions):
        self.name = name
        self.questions = questions

    @classmethod
    def from_data(cls, name, question_data):

        questions = []

        for item in question_data:
            question = Question(
                item["text"],
                item["answer"],
                item.get("choices")
            )

            questions.append(question)

        return cls(name, questions)

    def show_questions(self):

        print("\nDeck:", self.name)
        print("Total Questions:", len(self.questions))

        for number, question in enumerate(self.questions, start=1):
            print(f"{number}. {question.text}")


# FUNCTION: LOAD DECKS FROM JSON

def load_decks(path="decks.json"):

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    decks = {}

    for name, question_data in data.items():
        decks[name] = Deck.from_data(name, question_data)

    return decks
# CLASS 3: QUIZ SESSION
class QuizSession:
    def __init__(self, player_name, deck):
        self.player_name = player_name
        self.deck = deck
        self.score = 0
        self.total = len(deck.questions)

    def start(self):
        print("\n==============================")
        print("       QUIZ STARTED")
        print("==============================")
        print("Player:", self.player_name)
        print("Deck:", self.deck.name)

        for number, question in enumerate(self.deck.questions, start=1):
            print(f"\nQuestion {number}: {question.text}")

            if question.choices:
                for choice in question.choices:
                    print(choice)

            user_answer = input("Your answer: ")

            if question.check(user_answer):
                print("Correct answer!")
                self.score += 1
            else:
                print("Incorrect!")
                print("Correct answer:", question.answer)

        print("\n========== RESULT ==========")
        print("Player:", self.player_name)
        print("Score:", self.score, "/", self.total)

        percentage = (self.score / self.total) * 100
        print(f"Percentage: {percentage:.2f}%")
