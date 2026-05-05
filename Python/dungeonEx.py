password = "shadow"
maxAttemps = 5
for Attempts in range(1, maxAttemps + 1):
    guess = input(f"Attemps{Attempts}/{maxAttemps} Enter magic word: ").strip().lower()
    if guess == password:
        print("Door unlocked! You escaped!")
        break
    elif len(guess) == len(password):
        print("Close... but wrong magic.")
    elif len(guess) < len(password):
        print("The spell is too weak!")
    elif len(guess) > len(password):
        print("The spell is too powerful! The spell collapses.")
else:
    print("You're trapped here forever.")
