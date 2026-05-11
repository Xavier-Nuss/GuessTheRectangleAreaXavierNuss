
# This asks the use for the length
length = float(input("Enter the rectangle length: "))
#This asks the user for the width
width = float(input("Enter the rectangle width: "))
#This asks the user to guess the area of the rectangle
guess = float(input("Guess the area of the rectangle: "))
#This calculates the area of the rectangle
realarea = length * width
#This checks if the user's guess is correct or incorrect
if guess == realarea:
    #This prints that the user is correct and shows the area
    print("Correct! The area is", realarea)
    #This show them the real area of the rectangle if they were wrong
else:
    print("Sorry, that is not correct.")
    print("The actual area is", realarea)
