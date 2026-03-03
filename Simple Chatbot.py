# Simple Rule-Based Chatbot

print("🤖 Hello! I am a Simple Chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")
    
    elif "how are you" in user:
        print("Bot: I am fine! Thank you for asking.")
    
    elif "your name" in user:
        print("Bot: I am a Rule-Based Chatbot.")
    
    elif "time" in user:
        import datetime
        now = datetime.datetime.now()
        print("Bot: Current time is", now.strftime("%H:%M:%S"))
    
    elif "date" in user:
        import datetime
        today = datetime.date.today()
        print("Bot: Today's date is", today)
    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day 😊")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")
