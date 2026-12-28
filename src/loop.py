# Some thoughts:
#   - checking if word != quit on each turn is inefficient
#   - can the iteration check (x = 0) be done in a more efficient way?

# The word entered by the user
word = None
# Not sure what this var should be called... what is the standard here?
word_submitted_yet = False
# This seems like a sensible name for the app's response var
# Response sent by the app
response = None

def wordLoop(word_submitted_yet):
    response = "app: Enter a word"
    word = input("user: ")
    response = "app: Your word is `" + word + "` please enter a new word:"
    if word != "quit":
        print(response)
        wordLoop(True)
    else:
        print("app: goodbye :)")

wordLoop(False)
