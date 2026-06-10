# 🤖 ChatBot v2.0 — Rule-Based Python Chatbot

A simple yet feature-rich **rule-based chatbot** built with pure Python.  
No external libraries required — just Python's built-in `datetime` and `random` modules.

---

## 📌 Features

| Category | Commands |
|---|---|
| **Greetings** | hello, hi, hey, good morning/evening/night |
| **Live Time** | what time is it, what is the time |
| **Live Date** | what is the date, what is today |
| **Live Day** | which day is it today, what day is it |
| **Live Year/Month** | what year is it, what month is it |
| **Jokes** | tell me a joke, make me laugh |
| **Fun Facts** | tell me a fact, fun fact |
| **Quotes** | motivate me, inspire me, give me a quote |
| **Tech Q&A** | what is python, what is ai, what is coding |
| **Small Talk** | i am sad/happy, thank you, i love you, sorry |
| **About Bot** | who are you, are you human, who made you |
| **Farewells** | bye, goodbye, take care, see you |
| **Exit** | quit, exit, stop |

> Type **`help`** inside the chatbot to see the full command menu with descriptions.

---

## 🚀 How to Run

```bash
python chatbot.py
```

No installation needed — works with any Python 3.6+ installation.

---

## 🧠 Key Python Concepts Used

- `if-elif` — branching logic for response matching
- **Functions** — modular design (`get_response`, `get_dynamic_response`, `get_help_text`)
- **`while` loop** — keeps the chat session alive
- **`input()` / `print()`** — all user interaction
- **Dictionary** — maps user phrases to responses
- **`datetime` module** — real-time time, date, day, month, year
- **`random` module** — picks random jokes, facts, and quotes

---

## 📁 Project Structure

```
ChatBot/
└── chatbot.py      # Main chatbot script (single file)
└── README.md       # Project documentation
```

---

## 💡 Sample Session

```
You  >>  hello
Bot  >>  Hi there! How can I help you today?

You  >>  what time is it
Bot  >>  The current time is: 10:15 PM  (22:15 in 24hr format)

You  >>  tell me a joke
Bot  >>  Why do programmers prefer dark mode? Because light attracts bugs! XD

You  >>  motivate me
Bot  >>  Quote: 'Believe you can and you're halfway there.' -- Theodore Roosevelt

You  >>  exit
Bot  >>  Goodbye! It was great chatting with you!
```

---

## 🏷️ Task Info

> **Task 4** — Basic Chatbot  
> Part of a Python learning project series.
