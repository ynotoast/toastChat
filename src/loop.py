# Some thoughts:
#   - checking if word != quit on each turn is inefficient
#   - can the iteration check (x = 0) be done in a more efficient way?

# Not sure what this var should be called... what is the standard here?
word_submitted_yet = False # Has the word been submitted yet?
word = None # The word entered by the user
response = None # Response sent by the app

# Take a word as user input, output the word OR quit if the word is "quit"
def wordLoop(word_submitted_yet): # wondering if I should take `word` as a parameter, but this works so far
    if word_submitted_yet == False:
        print("app: Enter a word...")
    word = input("user: ")
    response = "app: Your word is `" + word + "` please enter a new word:"
    if word != "quit":
        print(response)
        wordLoop(True)
    else:
        print("app: goodbye :)")

wordLoop(False)
