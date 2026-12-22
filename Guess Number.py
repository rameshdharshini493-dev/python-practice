secert_number=25

while True:
    guess=int(input("Guess a number between 1 and 50:"))
    if guess == secert_number:
        print("Congratulations!Correct Guess!")
        break
    elif guess < secert_number:
        print("Ahh! U Guessed Too Low! Try Again.")
    else:
        print("Ahh! U Guessed To High! Try Again.")
    
