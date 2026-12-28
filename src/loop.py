response = "app: Enter a word..." # Response sent by the app
word = None # word entered by the user, word must be defined before it can be used as a parameter in word_loop
closing_message = "\napp: goodbye :)"

# Take a word as user input, IF the word is not "quit" then output the word, else quit
def word_loop(word, response):
    print(response)
    word = input("user: ")
    while word.lower().strip() != "quit":
        response = "app: your word is `" + word + "` please enter a new word"
        print(response)
        word = input("user: ")

# Call word_loop until KeyboardInterrupt or function returns
try:
    word_loop(word, response)
except KeyboardInterrupt:
    print(closing_message)
except EOFError:
    print(closing_message)
else:
    print(closing_message)
