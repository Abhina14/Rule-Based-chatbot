import random
responses = {
    "hello" : [
        "Hello! How can I help You?",
        "Hi there",
        "Heyy, how can i help you?",
        "Hello so nice to meet you.."
    ],
    "how are you" : [
        "I am doing good!, what about you",
        "I am fine. Thanks for asking",
        "I am doing well"
    ],

    "your name" : [
        "My name is Python-Rule-Based chatBOt"
    ],

    "help" : [
        "sure! tell me what help you need ?"
    ],

    "bye" : [
        "Goodbye !"
    ]
}

print("Hi I am Python-rule-based chatBOT! Wlcome to my area")
print("Type 'bye' to exit the chat.")
while True:
    user_input = input("\nYou : ").lower().strip()
    if user_input == " ":
        print("Bot : Please typensomething.")
        continue
    matched = False
    for keyword, reply_list in responses.items():
        if keyword in user_input:
            print("Bot : ",random.choice(reply_list))
            matched = True
            break
    if user_input == "bye":
            break
    if not matched:
            {
                print("Bot : Sorry, I don't understand that." \
                "\n Try asking something else.")
            }