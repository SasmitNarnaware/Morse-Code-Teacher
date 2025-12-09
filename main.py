import time
import winsound
import random

morse = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
}

words = ["HELLO", "HELP", "CODE", "WORLD", "SOS", "HI"]


def beep(code):
    for symbol in code:
        if symbol == '.':
            winsound.Beep(800, 150)   
        else:
            winsound.Beep(800, 400)   
        time.sleep(0.1)


def practice_letters():
    for letter in morse:
        code = morse[letter]
        print(f"\nLetter: {letter}  Morse: {code}")
        beep(code)  # play sound
        while True:
            user = input("Enter = next, r = replay: ").lower()
            if user == "":
               break
            elif user == "r":
               beep(code)
            elif user == "exit":
                break
            else:   
               print("Invalid input.")
    print("\n✔ Letter practice complete!")


def practice_words():
    word = random.choice(words)
    print("\nDecode the word shown in Morse!")

    morse_str = " ".join(morse[ch] for ch in word)
    print(f"Morse: {morse_str}")
    
    
    for ch in word:
        beep(morse[ch])
        time.sleep(0.3)

    user = input("\nYour answer (letters): ").upper()
    if user == word:
        print("✔ Correct!\n")
    else:
        print(f"❌ Wrong! Answer was {word}\n")


# ------------ MAIN LOOP --------------
while True:
    print("\n--- Morse Teacher ---")
    print("p1 = Learn letters A-Z")
    print("p2 = Word practice test")
    print("exit = stop")

    choice = input("Enter mode: ").lower()

    if choice == "p1":
        practice_letters()

    elif choice == "p2":
        practice_words()

    elif choice == "exit":
        break

    else:
        print("Invalid input.\n")
