# Some thoughts:
#   - checking if word != quit on each turn is inefficient
#   - can the iteration check (x = 0) be done in a more efficient way?

# feels like setting word to null is good practice
word = None
# Not sure what this var should be called... what is the standard here?
first_time = True

while word != "quit":
    if first_time == True:
        print("app: Enter a word")
        # putting first_time into this if statement, but considered putting it at the end of the while... this approach seems more efficient
        first_time = False
    word = input("user: ")
    if word != "quit":
        print("app: Your word is `" + word + "` please enter a new word:")

print("app: goodbye :)")
