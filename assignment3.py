def shout(word):
    print(word + "!!!")
shout("Erimmie")
shout("Fashion")
shout("World")
shout("There's something for everyone")

def multiply(a, b):
    return a * b
result = multiply(2, 5)
print(result)

def is_even(number):
    return number % 2 == 0
for number in range(1, 21):
    print(number, is_even(number))