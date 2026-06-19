while True:
    message = input("You: ").lower()

    if message == "hi" or message == "hii" or message == "hiii":
        print("Bot: Hi!")

    elif message == "how are you":
        print("Bot: I'm fine. thanks!")

    elif message == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot:  I don't understand.")