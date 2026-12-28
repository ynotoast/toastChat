response = None # Response sent by the app (lower)

print("app: Enter a word...")
word = input("user: ")
print(word)

# Take a word as user input, output the word OR quit if the word is "quit"
def wordLoop(word):
    response = "app: Your word is `" + word + "` please enter a new word:"
    if word.lower().strip() != "quit":
        print(response)
        word = input("user: ")
        wordLoop(word)
    else:
        return print("app: goodbye :)")

try:
    wordLoop(word)
except: KeyboardInterrupt
# It would be great if we could also except when quit is entered it feels more logical, but I dont know how we would do this.
