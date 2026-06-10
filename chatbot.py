
import sys
import datetime
import random

# Fix Windows console encoding
if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")


# ─────────────────────────────────────────────────────
# 1. STATIC RESPONSES DICTIONARY
# ─────────────────────────────────────────────────────
responses = {

    # ── Greetings ──────────────────────────────────
    "hello":              "Hi there! How can I help you today?",
    "hi":                 "Hey! Nice to meet you!",
    "hey":                "Hey hey! What's up?",
    "good morning":       "Good morning! Hope you have a great day!",
    "good afternoon":     "Good afternoon! Hope your day is going well!",
    "good evening":       "Good evening! How was your day?",
    "good night":         "Good night! Sweet dreams!",

    # ── How are you ────────────────────────────────
    "how are you":        "I'm doing great, thanks for asking! How about you?",
    "how are you doing":  "I'm fantastic! Ready to chat. How are you?",
    "what's up":          "Not much, just here to chat! What about you?",
    "are you okay":       "Yes, I'm perfectly fine! Thanks for caring :)",
    "are you happy":      "Always happy when I'm chatting with you!",
    "are you tired":      "Bots don't get tired! I'm always here for you.",

    # ── About the bot ──────────────────────────────
    "what is your name":  "I'm ChatBot -- your friendly Python assistant!",
    "who are you":        "I'm ChatBot, built with Python and love <3",
    "what can you do":    "I can tell you the time, date, day, jokes, facts, quotes and more! Try asking!",
    "are you a robot":    "Yes! I'm a rule-based chatbot written in Python.",
    "are you human":      "Nope! I'm a bot. But I try my best to be helpful :)",
    "are you real":       "I'm as real as Python code can be!",
    "who made you":       "I was created using Python as part of Task 4 -- a basic chatbot project!",

    # ── Fun / Jokes ────────────────────────────────
    "tell me a joke":     "JOKE",   # handled dynamically
    "joke":               "JOKE",
    "i'm bored":          "Let's chat! Ask me the time, a joke, or a fun fact!",
    "make me laugh":      "JOKE",

    # ── Fun Facts ──────────────────────────────────
    "tell me a fact":     "FACT",
    "fun fact":           "FACT",
    "give me a fact":     "FACT",

    # ── Motivation / Quotes ────────────────────────
    "motivate me":        "QUOTE",
    "inspire me":         "QUOTE",
    "give me a quote":    "QUOTE",
    "i need motivation":  "QUOTE",

    # ── Python / Tech ──────────────────────────────
    "what is python":     "Python is a beginner-friendly, powerful programming language. Perfect for chatbots!",
    "what is coding":     "Coding is writing instructions for computers using a programming language. You're learning it!",
    "what is ai":         "AI stands for Artificial Intelligence -- teaching machines to think like humans!",
    "what is a chatbot":  "A chatbot is a program that simulates conversation with users. Like me!",

    # ── Emotions / Small talk ──────────────────────
    "i love you":         "Aww, that's sweet! I like you too :)",
    "i hate you":         "Oh no! I'm sorry to hear that. Let me try to make it up to you!",
    "thank you":          "You're welcome! Happy to help.",
    "thanks":             "Anytime! :)",
    "sorry":              "No worries at all! It's okay.",
    "i am sad":           "I'm sorry to hear that. Remember, tough times don't last. You've got this!",
    "i am happy":         "That's amazing! Happiness looks great on you!",
    "i am hungry":        "Time to grab a snack! But finish chatting with me first :)",
    "i am tired":         "Rest is important! Take a break when you need it.",
    "i am bored":         "Let me entertain you! Ask me for a joke, fact, or quote!",
    "you are great":      "Thank you so much! You are great too!",
    "you are awesome":    "Thanks! You are pretty awesome yourself!",

    # ── Help ───────────────────────────────────────
    "help":               "HELP",

    # ── Farewells ──────────────────────────────────
    "bye":                "Goodbye! It was nice talking to you. Take care!",
    "goodbye":            "See you later! Have a wonderful day!",
    "see you":            "See you soon!",
    "take care":          "You too! Stay safe and keep smiling!",
    "see you later":      "Later! Come back anytime :)",

    # ── Exit signals ───────────────────────────────
    "quit":               "EXIT",
    "exit":               "EXIT",
    "stop":               "EXIT",
}


# ─────────────────────────────────────────────────────
# 2. DYNAMIC CONTENT BANKS
# ─────────────────────────────────────────────────────
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs! XD",
    "Why did the computer go to the doctor? Because it had a virus!",
    "How many programmers does it take to change a light bulb? None -- it's a hardware problem!",
    "Why do Python programmers wear glasses? Because they can't C!",
    "What do you call a sleeping dinosaur? A dino-snore!",
    "Why can't you give Elsa a balloon? Because she'll let it go!",
    "What did the ocean say to the beach? Nothing, it just waved!",
    "Why did the math book look so sad? Because it had too many problems!",
]

facts = [
    "Honey never spoils -- archaeologists found 3000-year-old honey in Egyptian tombs!",
    "Octopuses have three hearts and blue blood!",
    "A group of flamingos is called a 'flamboyance'.",
    "Bananas are slightly radioactive due to potassium-40.",
    "The Python language was named after 'Monty Python', not the snake!",
    "The first computer bug was a real bug -- a moth found in a relay in 1947.",
    "There are more stars in the universe than grains of sand on all Earth's beaches.",
    "A day on Venus is longer than a year on Venus!",
]

quotes = [
    "'The only way to do great work is to love what you do.' -- Steve Jobs",
    "'In the middle of every difficulty lies opportunity.' -- Albert Einstein",
    "'It does not matter how slowly you go as long as you do not stop.' -- Confucius",
    "'Success is not final, failure is not fatal -- it is the courage to continue that counts.' -- Churchill",
    "'Believe you can and you're halfway there.' -- Theodore Roosevelt",
    "'The future belongs to those who believe in the beauty of their dreams.' -- Eleanor Roosevelt",
    "'Code is like humor. When you have to explain it, it's bad.' -- Cory House",
]


# ─────────────────────────────────────────────────────
# 3. HELP TEXT GENERATOR
# ─────────────────────────────────────────────────────
def get_help_text() -> str:
    """
    Returns a neatly formatted list of ALL supported inputs
    grouped by category, with a description for each.
    """
    line = "-" * 56
    sections = [
        ("GREETINGS", [
            ("hello / hi / hey",           "Start a conversation"),
            ("good morning",               "Morning greeting"),
            ("good afternoon",             "Afternoon greeting"),
            ("good evening",               "Evening greeting"),
            ("good night",                 "Night greeting"),
        ]),
        ("HOW ARE YOU", [
            ("how are you",                "Ask how the bot is doing"),
            ("how are you doing",          "Same as above, alternate form"),
            ("what's up",                  "Casual check-in"),
            ("are you okay",               "Ask if the bot is okay"),
            ("are you happy / tired",      "Ask the bot's mood"),
        ]),
        ("DATE & TIME  (live)", [
            ("what time is it",            "Get the current time (12hr + 24hr)"),
            ("which day is it today",      "Get today's day name (e.g. Monday)"),
            ("what is the date",           "Get today's full date"),
            ("what year is it",            "Get the current year"),
            ("what month is it",           "Get the current month"),
            ("what is today",              "Get day + date + time together"),
        ]),
        ("FUN & ENTERTAINMENT", [
            ("tell me a joke",             "Get a random joke"),
            ("joke / make me laugh",       "Same as above"),
            ("tell me a fact",             "Get a random fun fact"),
            ("fun fact / give me a fact",  "Same as above"),
            ("motivate me",                "Get a motivational quote"),
            ("inspire me / give me a quote", "Same as above"),
            ("i need motivation",          "Ask for encouragement"),
        ]),
        ("ABOUT THE BOT", [
            ("what is your name",          "Learn the bot's name"),
            ("who are you",               "Find out who made the bot"),
            ("what can you do",           "Overview of bot capabilities"),
            ("are you a robot",           "Check if bot is a robot"),
            ("are you human",             "Confirm bot is not human"),
            ("are you real",              "Philosophical bot question :)"),
            ("who made you",              "Find out the bot's creator"),
        ]),
        ("TECH TOPICS", [
            ("what is python",             "Learn about Python language"),
            ("what is coding",             "Learn what coding means"),
            ("what is ai",                 "Learn about Artificial Intelligence"),
            ("what is a chatbot",          "Learn what a chatbot is"),
        ]),
        ("EMOTIONS & SMALL TALK", [
            ("i love you",                 "Express love to the bot"),
            ("i hate you",                 "Express frustration"),
            ("thank you / thanks",         "Thank the bot"),
            ("sorry",                      "Apologize"),
            ("i am sad",                   "Share that you're sad"),
            ("i am happy",                 "Share that you're happy"),
            ("i am hungry / tired / bored","Share how you feel"),
            ("you are great / awesome",    "Compliment the bot"),
            ("i'm bored",                  "Tell the bot you're bored"),
        ]),
        ("FAREWELLS", [
            ("bye / goodbye",              "Say goodbye"),
            ("see you / see you later",    "Casual farewell"),
            ("take care",                  "Warm goodbye"),
        ]),
        ("EXIT", [
            ("quit / exit / stop",         "Close the chatbot"),
        ]),
    ]

    parts = []
    parts.append(line)
    parts.append("  CHATBOT HELP MENU -- All Supported Commands")
    parts.append(line)

    for category, commands in sections:
        parts.append(f"\n  [{category}]")
        for cmd, desc in commands:
            parts.append(f"    {cmd:<38}-> {desc}")

    parts.append(f"\n{line}")
    parts.append("  Tip: commands are case-insensitive and flexible!")
    parts.append(line)
    return "\n".join(parts)


# ─────────────────────────────────────────────────────
# 4. DYNAMIC RESPONSE HANDLER
# ─────────────────────────────────────────────────────
def get_dynamic_response(cleaned: str) -> str | None:
    """
    Handle queries that need real-time data:
    time, date, day, year, month, etc.
    Returns None if no dynamic match is found.
    """
    now = datetime.datetime.now()

    # ── Current Time ───────────────────────────────
    if any(k in cleaned for k in ["what time", "what is the time", "current time", "time is it", "tell me the time", "the time"]):
        return f"The current time is: {now.strftime('%I:%M %p')}  ({now.strftime('%H:%M')} in 24hr format)"

    # ── Current Day ────────────────────────────────
    if any(k in cleaned for k in ["what day", "which day", "day is it", "day today", "today's day"]):
        return f"Today is {now.strftime('%A')}!"

    # ── Current Date ───────────────────────────────
    if any(k in cleaned for k in ["what is the date", "today's date", "current date", "date today", "what date"]):
        return f"Today's date is: {now.strftime('%d %B %Y')} ({now.strftime('%d/%m/%Y')})"

    # ── Current Year ───────────────────────────────
    if any(k in cleaned for k in ["what year", "current year", "which year"]):
        return f"The current year is {now.year}."

    # ── Current Month ──────────────────────────────
    if any(k in cleaned for k in ["what month", "current month", "which month"]):
        return f"The current month is {now.strftime('%B')} ({now.strftime('%m')})."

    # ── Full Date + Time ───────────────────────────
    if any(k in cleaned for k in ["what is today", "today's info", "full date"]):
        return (
            f"Here's everything about right now:\n"
            f"   Day   : {now.strftime('%A')}\n"
            f"   Date  : {now.strftime('%d %B %Y')}\n"
            f"   Time  : {now.strftime('%I:%M %p')}"
        )

    return None   # no dynamic match


# ─────────────────────────────────────────────────────
# 4. CORE FUNCTION: Get bot reply
# ─────────────────────────────────────────────────────
def get_response(user_input: str) -> str:
    """
    1. Check dynamic handlers (time, date, day...)
    2. Check static dictionary (exact match)
    3. Check static dictionary (partial/keyword match)
    4. Return fallback
    """
    cleaned = user_input.strip().lower()

    # ── Step 1: Dynamic responses ──────────────────
    dynamic = get_dynamic_response(cleaned)
    if dynamic:
        return dynamic

    # ── Step 2: Exact match ────────────────────────
    if cleaned in responses:
        reply = responses[cleaned]
    else:
        # ── Step 3: Partial/keyword match ──────────
        reply = None
        for key, value in responses.items():
            if key in cleaned:
                reply = value
                break

    # ── Step 4: Fallback ───────────────────────────
    if reply is None:
        return (
            "Hmm, I'm not sure how to respond to that.\n"
            "   Try: 'what time is it', 'what day is it', 'tell me a joke', or type 'help'."
        )

    # ── Handle special tokens ──────────────────────
    if reply == "JOKE":
        return random.choice(jokes)
    if reply == "FACT":
        return "Fun Fact: " + random.choice(facts)
    if reply == "QUOTE":
        return "Quote: " + random.choice(quotes)
    if reply == "HELP":
        return get_help_text()

    return reply


# ─────────────────────────────────────────────────────
# 5. DISPLAY HELPERS
# ─────────────────────────────────────────────────────
def print_banner():
    """Print a welcome banner when the chatbot starts."""
    now = datetime.datetime.now()
    print("=" * 56)
    print("        [BOT]  ChatBot v2.0 -- Enhanced Edition       ")
    print("=" * 56)
    print(f"  Today : {now.strftime('%A, %d %B %Y')}   |   Time: {now.strftime('%I:%M %p')}")
    print("-" * 56)
    print("  Ask me: time, date, jokes, facts, quotes & more!")
    print("  Type 'help' to see all features  |  'exit' to quit")
    print("=" * 56)
    print()


def print_divider():
    print("-" * 56)


# ─────────────────────────────────────────────────────
# 6. MAIN CHAT LOOP
# ─────────────────────────────────────────────────────
def run_chatbot():
    """
    Main loop:
      - Continuously reads user input
      - Routes to dynamic or static response handler
      - Exits when the user types 'quit', 'exit', or 'stop'
    """
    print_banner()

    while True:
        # ── Get user input ─────────────────────────
        try:
            user_input = input("You  >>  ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot  >>  Goodbye! See you next time!")
            break

        # ── Skip empty input ───────────────────────
        if not user_input:
            print("Bot  >>  Please type something! Type 'help' to see what I can do.\n")
            continue

        # ── Get response ───────────────────────────
        reply = get_response(user_input)

        if reply == "EXIT":
            print("Bot  >>  Goodbye! It was great chatting with you!")
            print_divider()
            break

        print(f"Bot  >>  {reply}\n")


# ─────────────────────────────────────────────────────
# 7. ENTRY POINT
# ─────────────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
