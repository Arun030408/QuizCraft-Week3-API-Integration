# 🎯 QuizCraft – Flashcard & Quiz Trainer

### An Interactive Python Quiz Application with Online API Integration

QuizCraft is a command-line-based quiz and flashcard application developed using Python as part of my **SkillMe Python Engineering Internship**.

The application allows users to practice knowledge through multiple quiz decks, track their performance, and access fresh questions from the Open Trivia Database (OpenTDB) API.

It combines Object-Oriented Programming, JSON data management, modular programming, and API integration to create an interactive learning experience.

---

## 🚀 Project Objectives

- Develop an interactive quiz application using Python.
- Apply Object-Oriented Programming concepts.
- Organize questions using JSON files.
- Implement reusable Python modules.
- Integrate an external API to retrieve online questions.
- Maintain player progress and performance statistics.
- Handle network errors and support offline quiz access.

---

## ✨ Key Features

### 1. Multiple Quiz Decks
- Select from available quiz categories.
- Includes India General Knowledge and Python Basics.
- Load questions dynamically from JSON files.

### 2. Online Quiz Integration
- Integrated with the Open Trivia Database API.
- Fetch fresh questions from an external source.
- Supports Easy, Medium and Hard difficulty levels.
- Allows users to choose the number of questions.

### 3. Interactive Multiple-Choice Questions
- Four answer options for each question.
- Randomized answer choices.
- Automatic answer validation.
- Immediate feedback on answers.

### 4. Player Performance Tracking
- Records player names.
- Tracks quiz attempts.
- Calculates scores and percentages.
- Maintains best scores.
- Displays player statistics.

### 5. Save Online Questions as New Decks
- Save fetched online questions with a custom deck name.
- Store questions in `decks.json`.
- Access saved decks after restarting the application.
- Play saved online decks without an internet connection.

### 6. Error Handling and Offline Support
- Handles network connection failures.
- Includes request timeout handling.
- Handles invalid API responses.
- Displays friendly error messages.
- Keeps local quiz functionality available when online questions cannot be fetched.

---

## 🛠️ Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Question and progress storage |
| Requests | API communication |
| OpenTDB API | Online quiz questions |
| Random | Shuffling questions and choices |
| HTML module | Decoding HTML entities |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
QuizCraft/
│
├── quiz_app.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── progress.json
├── test_api.py
├── test_models.py
└── README.md
```

### File Descriptions

- **quiz_app.py:** Main application, menu system and quiz execution.
- **models.py:** Defines quiz classes, question validation and quiz sessions.
- **storage.py:** Handles saving and loading player progress.
- **api.py:** Connects to OpenTDB and processes online questions.
- **decks.json:** Stores quiz categories and questions.
- **progress.json:** Stores player performance data.
- **test_api.py:** Tests API question fetching and answer validation.
- **test_models.py:** Tests quiz model functionality.

---

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.x
- Visual Studio Code (recommended)
- Internet connection for online quizzes

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd QuizCraft-Flashcard-Quiz-Trainer
```

### Step 3: Install Dependencies

```bash
pip install requests
```

### Step 4: Run the Application

```bash
python quiz_app.py
```

---

## 🎮 Application Menu

```text
==============================
          QUIZCRAFT
==============================

1. Select Deck and Play Quiz
2. View Player Statistics
3. Play Online Quiz
4. Quit
```

Users can choose a local deck, view their performance, or fetch questions online.

---

## 🌐 API Integration

QuizCraft uses the **Open Trivia Database (OpenTDB)** API to retrieve multiple-choice questions.

API Endpoint:

`https://opentdb.com/api.php`

The application:
- Sends requests with configurable question count and difficulty.
- Processes JSON responses.
- Decodes HTML entities.
- Shuffles answer choices.
- Handles unsuccessful responses and network errors.

API Website: https://opentdb.com/

---

## 🧪 Testing and Validation

The following features were tested:

- [x] Local quiz execution
- [x] Online question fetching
- [x] Difficulty selection
- [x] Randomized answer choices
- [x] Correct and incorrect answer validation
- [x] Score calculation
- [x] Player statistics
- [x] Saving online questions as new decks
- [x] Loading saved decks after restarting
- [x] Network error handling
- [x] Local quiz availability without internet

---

## 📚 Concepts Learned

Through this project, I gained practical experience in:

1. Python Object-Oriented Programming.
2. Classes and objects.
3. Functions and modular programming.
4. JSON file handling.
5. Working with external REST APIs.
6. HTTP requests and response handling.
7. Exception handling.
8. Data processing and validation.
9. Software testing and debugging.
10. GitHub project management.

---

## 🔮 Future Improvements

- Add more quiz categories.
- Implement a category selection feature.
- Add a graphical user interface (GUI).
- Introduce a leaderboard.
- Add flashcard revision mode.
- Improve player progress visualization.

---

## 👨‍💻 Developer

**ARUNKUMAR. S**

Electronics and Communication Engineering Undergraduate

**Python Engineering Intern – SkillMe**

GitHub: https://github.com/Arun030408

LinkedIn:**LinkedIn:** [ARUNKUMAR S.] (https://www.linkedin.com/in/mr-s-arun-kumar-0296aa397/)

---

## 🏁 Internship Milestone

**SkillMe Python Engineering Internship – Week 3**

Project: QuizCraft – Flashcard & Quiz Trainer

Task: Import Questions from a Free API

*Learning by building, testing, and improving real-world applications.*

