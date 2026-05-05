def find_positions(secret_word, guessed_letter):
    positions = []
    for i in range(len(secret_word)):
        if secret_word[i] == guessed_letter:
            positions.append(i)
    return positions


def display_word(display):
    print(" ".join(display))


secret_word = "loops"
max_tries = 5
display = []

for letter in secret_word:
    display.append("_")

while max_tries > 0:
    display_word(display)
    print(f"Tries remaining: {max_tries}")
    guessed_letter = input("Guess a letter: ")
    positions = find_positions(secret_word, guessed_letter)
    if len(positions) > 0:
        print("Correct!")
        for i in positions:
            display[i] = guessed_letter
    else:
        print("Wrong!")
        max_tries = max_tries - 1
    if "_" not in display:
        display_word(display)
        print("You won!")
        break
else:
    print(f"You lost :( The word was: {secret_word}")
