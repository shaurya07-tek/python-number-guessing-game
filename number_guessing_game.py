secret=8
guess=int(input("Guess: "))
while guess != secret:
	if guess<secret:
	    print("too low!")
    else:
		print("too high")
    guess=int(input("Guess: "))
print("correct,you won!'')
