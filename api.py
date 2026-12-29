
import requests
import html
import random

from models import Question


# FUNCTION: FETCH QUESTIONS FROM OPEN TRIVIA API
def fetch_questions(amount, difficulty=None):

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty.lower()

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        # CHECK API RESPONSE CODE
        if data["response_code"] != 0:
            print("Unable to fetch questions.")
            print("API response code:", data["response_code"])
            return []

        questions = []

        # PROCESS EACH API QUESTION
        for item in data["results"]:

            question_text = html.unescape(item["question"])
            correct_answer = html.unescape(item["correct_answer"])

            incorrect_answers = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            # COMBINE AND SHUFFLE ANSWERS
            all_answers = incorrect_answers + [correct_answer]
            random.shuffle(all_answers)

            # ADD A, B, C, D LABELS
            choices = [
                f"{chr(65 + i)}) {answer}"
                for i, answer in enumerate(all_answers)
            ]

            # CREATE QUESTION OBJECT
            question = Question(
                question_text,
                correct_answer,
                choices
            )

            questions.append(question)

        return questions

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        return []

    except requests.exceptions.RequestException:
        print("Network error. Check your internet connection.")
        return []

    except (ValueError, KeyError):
        print("Invalid response received from the API.")
        return []
