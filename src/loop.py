response = "app: Enter a word..." # Response sent by the app (lower) - set to iniital vaule
word = None

# Take a word as user input, IF the word is not "quit" then output the word, else quit
def wordLoop(word, response):
    print(response)
    word = input("user: ")
    while word.lower().strip() != "quit":
        response = "your word is `" + word + "` please enter a new word"
        print(response)
        word = input("user: ")

# Call wordLoop until KeyboardInterrupt or function returns
try:
    wordLoop(word, response)
except KeyboardInterrupt:
    print("app: goodbye :)")
else:
    print("app: goodbye :)")
# It would be great if we could also except when quit is entered it feels more logical, but I dont know how we would do this.
