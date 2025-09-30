import random

easy_words = [
    "apple", "banana", "cherry", "date", "fig", "grape", "kiwi", "lemon"]
medium_words = [
    "avocado", "blueberry", "cantaloupe", "dragonfruit"]
hard_words = [
    "pomegranate", "watermelon", "blackberry", "cranberry"]

print("welcome to password guessing game")
print("choose a difficulty level: easy, medium, hard")

level = input('Enter difficulty : ').lower()
if level == 'easy':
    secret = random.choice(easy_words)
elif level == 'medium':
    secret = random.choice(medium_words)
elif level == 'hard':
    secret = random.choice(hard_words)
else:
    print("invalid choice. Defaulting it to easy")
    secret = random.choice(easy_words)

attempts = 0
print("\nEnter the secret password")

while True:
    guess = input("Enter your guess : ").lower()
    attempts += 1

    if guess == secret:
        print(f'congratulation .. you guessed correctly in  {attempts} attempts')
        break

    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "-"

    print("Hint : ", hint)
print("game over")