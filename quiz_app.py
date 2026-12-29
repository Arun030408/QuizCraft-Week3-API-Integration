
import json

from models import load_decks, QuizSession, Deck
from storage import load_progress, save_progress
from api import fetch_questions


# LOAD QUESTION DECKS
decks = load_decks()

# LOAD PLAYER PROGRESS
progress = load_progress()


# FUNCTION 1: MAIN MENU
def show_menu():
    print("\n==============================")
    print("          QUIZCRAFT")
    print("==============================")
    print("1. Select Deck and Play Quiz")
    print("2. View Player Statistics")
    print("3. Play Online Quiz")
    print("4. Quit")

    return input("\nEnter your choice: ").strip()


# FUNCTION 2: DECK SELECTION
def select_deck():

    print("\nAvailable Decks:")

    deck_names = list(decks.keys())

    for number, name in enumerate(deck_names, start=1):
        print(f"{number}. {name}")

    choice = input("\nSelect a deck: ").strip()

    if choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(deck_names):
            return decks[deck_names[choice - 1]]

    print("Invalid selection!")
    return None


# FUNCTION 3: UPDATE PLAYER PROGRESS
def update_progress(player_name, deck_name, score, total_questions):

    if player_name not in progress:
        progress[player_name] = {}

    if deck_name not in progress[player_name]:
        progress[player_name][deck_name] = {
            "attempts": 0,
            "best_score": 0,
            "total_questions": total_questions
        }

    stats = progress[player_name][deck_name]

    stats["attempts"] += 1

    if score >= stats["best_score"]:
        stats["best_score"] = score
        stats["best_total_questions"] = total_questions

    stats["total_questions"] = total_questions

    save_progress(progress)


# FUNCTION 4: PLAY LOCAL QUIZ
def play_quiz():

    player_name = input("\nEnter your name: ").strip()

    if not player_name:
        print("Player name cannot be empty!")
        return

    selected_deck = select_deck()

    if selected_deck is None:
        return

    quiz = QuizSession(player_name, selected_deck)
    quiz.start()

    update_progress(
        player_name,
        selected_deck.name,
        quiz.score,
        len(selected_deck.questions)
    )

    print("\nProgress saved successfully!")


# FUNCTION 5: VIEW PLAYER STATISTICS
def view_statistics():

    player_name = input("\nEnter player name: ").strip()

    if not player_name:
        print("Player name cannot be empty!")
        return

    if player_name not in progress:
        print("No statistics found for this player.")
        return

    print("\n========== PLAYER STATISTICS ==========")
    print("Player:", player_name)

    for deck_name, stats in progress[player_name].items():

        best_score = stats.get("best_score", 0)

        if deck_name in decks:
            total_questions = len(decks[deck_name].questions)
        else:
            total_questions = stats.get(
                "best_total_questions",
                stats.get("total_questions", 0)
            )

        print("\nDeck:", deck_name)
        print("Attempts:", stats.get("attempts", 0))

        if total_questions > 0:
            percentage = (best_score / total_questions) * 100

            print("Best Score:", best_score, "/", total_questions)
            print(f"Best Percentage: {percentage:.2f}%")
        else:
            print("Question total unavailable.")


# FUNCTION 6: SAVE ONLINE QUIZ AS A NEW DECK
def save_online_deck(online_deck):

    deck_name = input(
        "\nEnter a name for your new deck: "
    ).strip()

    if not deck_name:
        print("Deck name cannot be empty!")
        return

    if deck_name in decks:
        print("A deck with this name already exists!")
        return

    # Convert questions into JSON format
    question_data = []

    for question in online_deck.questions:

        item = {
            "text": question.text,
            "answer": question.answer
        }

        if question.choices:
            item["choices"] = question.choices

        question_data.append(item)

    # Read existing decks
    try:
        with open("decks.json", "r", encoding="utf-8") as file:
            data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    # Add new deck
    data[deck_name] = question_data

    # Save updated JSON file
    with open("decks.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    # Add to current application
    decks[deck_name] = Deck(deck_name, online_deck.questions)

    print(f"\n'{deck_name}' saved successfully!")
    print("You can now play this deck offline.")


# FUNCTION 7: PLAY ONLINE QUIZ
def play_online_quiz():

    print("\n========== ONLINE QUIZ ==========")

    player_name = input("\nEnter your name: ").strip()

    if not player_name:
        print("Player name cannot be empty!")
        return

    amount = input("How many questions? (1-10): ").strip()

    if not amount.isdigit() or not 1 <= int(amount) <= 10:
        print("Invalid question count!")
        return

    difficulty = input(
        "Choose difficulty (easy/medium/hard): "
    ).strip().lower()

    if difficulty not in ["easy", "medium", "hard"]:
        print("Invalid difficulty!")
        return

    questions = fetch_questions(int(amount), difficulty)

    if not questions:
        print("\nOnline questions are unavailable.")
        print("You can still play your saved local decks.")
        return

    online_deck = Deck("Online Quiz", questions)

    quiz = QuizSession(player_name, online_deck)
    quiz.start()

    update_progress(
        player_name,
        online_deck.name,
        quiz.score,
        len(online_deck.questions)
    )

    print("\nOnline quiz completed!")
    print("Progress saved successfully!")

    # Ask whether to save online questions
    choice = input(
        "\nDo you want to save this quiz as a new deck? (y/n): "
    ).strip().lower()

    if choice == "y":
        save_online_deck(online_deck)

    elif choice == "n":
        print("Online questions were not saved as a deck.")

    else:
        print("Invalid choice. Quiz was not saved as a deck.")


# FUNCTION 8: MAIN PROGRAM
def main():

    while True:

        choice = show_menu()

        if choice == "1":
            play_quiz()

        elif choice == "2":
            view_statistics()

        elif choice == "3":
            play_online_quiz()

        elif choice == "4":
            print("\nThank you for playing QuizCraft!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# RUN APPLICATION
if __name__ == "__main__":
    main()
