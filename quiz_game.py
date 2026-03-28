# quiz_game.py

import random  # Safe, as long as your file is NOT named random.py

print("Welcome to my computer Quiz!")

playing = input("Do you want to play a game? (y/n): ").lower()

if playing != 'y':
    quit()

print("\nOkay! Let's play :)")

# List of questions and answers
questions = [
    ("What does CPU stand for? ", "central processing unit"),
    ("Which data structure uses FIFO? ", "queue"),
    ("What does HTTP stand for? ", "hypertext transfer protocol"),
    ("Which language is primarily used for web page structure? ", "html"),
    ("What is the binary of decimal 5? ", "101"),
    ("What does RAM stand for? ", "random access memory")
]

# Randomize question order safely
random.shuffle(questions)

score = 0

for question, correct_answer in questions:
    answer = input(question).lower().strip()  # clean user input

    if answer == correct_answer:
        print("Correct :)")
        score += 1
    else:
        print(f"Wrong :( | Correct answer: {correct_answer}")

# Show final score
print(f"\nYou got {score} out of {len(questions)}")
print(f"Score: {(score / len(questions)) * 100:.2f}%")