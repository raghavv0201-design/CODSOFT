def greet():
    print("Bot: Hello! Welcome to CodSoft AI Chatbot 😊")

def goodbye():
    print("Bot: Goodbye! Have a nice day 👋")

def chatbot_response(user_input):
    
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! 😊"
    
    elif "your name" in user_input:
        return "I am a CodSoft AI Chatbot."
    
    elif "course" in user_input or "study" in user_input:
        return "That's great! Keep learning and growing 🚀"
    
    elif "help" in user_input:
        return "I can chat with you! Try asking about me, greetings, or general questions."
    
    elif "time" in user_input:
        import datetime
        return "Current time is: " + str(datetime.datetime.now().strftime("%H:%M:%S"))
    
    elif "bye" in user_input:
        return "bye"
    
    else:
        return "Sorry, I didn't understand that. Try something else!"

def run_chatbot():
    
    greet()
    
    while True:
        user_input = input("You: ")
        
        response = chatbot_response(user_input)
        
        if response == "bye":
            goodbye()
            break
        
        print("Bot:", response)

# Run chatbot
run_chatbot()