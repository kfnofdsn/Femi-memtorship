name = input("What is your name? ")
print(f"Hello, {name}! Nice to meet you, let start the quiz.")
questions = ["How many players are in a football team on the pitch?",
"How many subtitutions are allowed in a team?",
"What is the total number of players on the pitch for a football match?",
"How many minutes are played in the first half of a footbal match?",
"How many minutes is a football match played for?"
]

answers = [11, 5, 22, 45, 90]

def ask(question, correct_answer):
    print(question)
    user_answer = int(input("Your answer: "))
    if user_answer == correct_answer:
        print("Correct!")
        return True
    else:
        print("Wrong! The correct answer was", correct_answer)
        return False

def play():
    score = 0
    for i in range(len(questions)):
        if ask(questions[i], answers[i]):
            score = score + 1
    print("You scored", score, "out of", len(questions))
    print("This is", score / len(questions) * 100, "%")
    if score >= 3:
        print(f"Well done, you passed {name}!")
    else:
        print(f"You failed, try again {name}.")

play()