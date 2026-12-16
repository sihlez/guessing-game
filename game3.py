import random
secret = random.randint(1, 10)
guess = 0

for attempt in range(3):
    attempts_left = 3 - attempt
    guess = int(input(f"Guess a number - {attempts_left} attempts left: "))
    if guess == secret:
        print("YOU WIN!")
        break
    elif guess > secret:
        print("Too high!")
    else:
        print("Too low!")

if guess != secret:
    print("Game over! The secret was:")
    print(secret)
