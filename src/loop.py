# Some thoughts:
#   - checking if word != quit on each turn is inefficient
#   - can the iteration check (x = 0) be done in a more efficient way?
import time

# feels like setting word to null is good practice
word = ""
# only show "enter a word" prompt on the first iteration
x = 0

while word != "quit":
    if x == 0:
        print("app: Enter a word")
    word = input("user: ")
    if word != "quit":
        print("app: Your word is `" + word + "` please enter a new word:")
        x = 1

print("app: goodbye :)")
