# def shout(word):
#     print(word + "!!!")
# shout("Erimmie")
# shout("Fashion")
# shout("World")
# shout("There's something for everyone")

# def multiply(a, b):
#     return a * b
# result = multiply(2, 5)
# print(result)

# def is_even(number):
#     return number % 2 == 0
# for number in range(1, 21):
#     print(number, is_even(number))

def check_guess(guess, secret):
    if guess > secret:
        print("Too high!")
        return False
    elif guess < secret:
        print("Too low!")
        return False
    else:
        print("You got it! You Win!")
        return True
def play():
    secret = random.randint(1, 12)
    print("I'm thinking of a number between 1 and 10.")
    print("You have 4 attempts.")
    for attempt in range(1, 6):
        print(f"\nattempt {attempt} of 4")
        guess = int(input("Enter your guess: "))
        won = check_guess(guess, secret)
        if won:
            break
        if abs(guess - secret) ==1:
            print("So close!")
    else:
        print(f"\ngame over! The secret number was {secret}.")