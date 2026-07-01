def chatbot():
    responses = {
        "hello" : "hi ! how can i help you...",
        "hi" : "hii there...",
        "how are you" : "i am fine thanks for asking ...😃",
        "what is your name" : "i am tej nice to meet you...",
        "bye" : "goodbye have a nice day"
    }

    print("chatbot : hello ! , type bye to exit")

    while(True):
        user_input = input("You: ").strip().lower()

        if user_input in responses:
            print("tej : ", responses[user_input])
            if user_input == "bye":
                break
        else:
            print("sorry ! , i am not complete yet")
chatbot()

        