# Project 1: Rule-Based AI Chatbot
# DecodeLabs AI Internship

print("=" * 60)
print("🤖 Welcome to Rule-Based AI Chatbot")
print("I can answer simple predefined questions.")
print("Type 'help' to see what I can answer.")
print("Type 'bye', 'exit' or 'quit' anytime to quit.")
print("=" * 60)

while True:

    user = input("\nYou: ").strip().lower()

    if user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! 👋 Have a wonderful day.")
        break

    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! 😊 How can I help you today?")

    elif user == "good morning":
        print("Bot: Good Morning! ☀️")

    elif user == "good afternoon":
        print("Bot: Good Afternoon! 😊")

    elif user == "good evening":
        print("Bot: Good Evening! 🌇")

    elif user == "good night":
        print("Bot: Good Night! 🌙")

    elif "your name" in user:
        print("Bot: My name is RuleBot.")

    elif "who are you" in user:
        print("Bot: I am a Rule-Based AI Chatbot built using Python.")

    elif "who created you" in user:
        print("Bot: I was created by Neel using Python.")

    elif "your age" in user:
        print("Bot: I don't have an age because I am a chatbot.")

    elif "where are you from" in user:
        print("Bot: I live inside this Python program. 😄")

    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    elif "thank" in user:
        print("Bot: You're welcome! 😊")

    elif "what can you do" in user:
        print("Bot: I can answer simple predefined questions related to AI, programming and computers.")

    elif "help" in user:
        print("\nI can answer questions about:")
        print("• Greetings")
        print("• AI")
        print("• Python")
        print("• Java")
        print("• C")
        print("• C++")
        print("• HTML")
        print("• CSS")
        print("• JavaScript")
        print("• Computer")
        print("• CPU")
        print("• RAM")
        print("• ROM")
        print("• Internet")
        print("• Study Tips")
        print("• Exam Tips")
        print("• Internship")
        print("• Career")
        print("• Joke")
        print("• Motivation")
        print("• Favorite Language")
        print("• Project")
        print("• Machine Learning")
        print("• Deep Learning")

    elif "what is ai" in user or user == "ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif "artificial intelligence" in user:
        print("Bot: Artificial Intelligence enables machines to perform tasks like humans.")

    elif "machine learning" in user:
        print("Bot: Machine Learning is a branch of AI where computers learn from data.")

    elif "deep learning" in user:
        print("Bot: Deep Learning is an advanced field of Machine Learning using neural networks.")

    elif "rule based chatbot" in user:
        print("Bot: A Rule-Based Chatbot gives responses using predefined if-else rules.")

    elif "python" in user:
        print("Bot: Python is a popular programming language used in AI, Web Development and Data Science.")

    elif "java" in user:
        print("Bot: Java is an object-oriented programming language.")

    elif "c++" in user:
        print("Bot: C++ is used for software, games and system programming.")

    elif user == "c" or "c language" in user:
        print("Bot: C is a procedural programming language.")

    elif "html" in user:
        print("Bot: HTML is used to create web pages.")

    elif "css" in user:
        print("Bot: CSS is used to design web pages.")

    elif "javascript" in user:
        print("Bot: JavaScript makes websites interactive.")

    elif "favorite language" in user:
        print("Bot: My favorite programming language is Python. 🐍")

    elif "computer" in user:
        print("Bot: A computer is an electronic device that processes data.")

    elif "cpu" in user:
        print("Bot: CPU stands for Central Processing Unit.")

    elif "ram" in user:
        print("Bot: RAM stands for Random Access Memory.")

    elif "rom" in user:
        print("Bot: ROM stands for Read Only Memory.")

    elif "keyboard" in user:
        print("Bot: Keyboard is an input device.")

    elif "mouse" in user:
        print("Bot: Mouse is an input device.")

    elif "monitor" in user:
        print("Bot: Monitor is an output device.")

    elif "internet" in user:
        print("Bot: The Internet connects millions of computers worldwide.")

    elif "wifi" in user:
        print("Bot: Wi-Fi is a wireless technology for Internet access.")

    elif "college" in user:
        print("Bot: College helps you gain knowledge and practical skills.")

    elif "study" in user:
        print("Bot: Study daily and practice regularly.")

    elif "exam" in user:
        print("Bot: Revise important topics and solve previous papers.")

    elif "internship" in user:
        print("Bot: Internships provide practical industry experience.")

    elif "career" in user:
        print("Bot: Keep learning new skills and build projects.")

    elif "motivate me" in user:
        print("Bot: Believe in yourself. Success comes from consistency. 💪")

    elif "success" in user:
        print("Bot: Hard work + Smart work = Success.")

    elif "joke" in user:
        print("Bot: Why do programmers love Python?")
        print("Bot: Because it's easy to 'byte' into! 😂")

    elif "fact" in user:
        print("Bot: Fun Fact: Python was named after Monty Python, not the snake!")

    elif "favorite color" in user:
        print("Bot: I like Blue. 💙")

    elif "favorite food" in user:
        print("Bot: I don't eat, but Pizza looks delicious! 🍕")

    elif "can you sing" in user:
        print("Bot: I can only sing in binary! 😂")

    elif "do you sleep" in user:
        print("Bot: No, I work 24 hours a day. 😄")

    elif "project" in user:
        print("Bot: This project demonstrates a Rule-Based AI Chatbot using Python and if-else statements.")

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see the list of supported questions.")
        
        