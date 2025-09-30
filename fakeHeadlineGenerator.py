
import random;
subjects = [
    "politics",
    "sports",
    "technology",
    "entertainment",
    "health",
    "business",
    "science",
    "world",
    "travel",
    "food"
]
actions = [
    "who are doing",
    "the impact of",
    "the future of",
    "the rise of",
    "the challenges of",
    "the benefits of",
    "the evolution of",
    "the role of",
    "the importance of",
    "the trends in"

]
objects = [
    "climate change",
    "artificial intelligence",
    "mental health",
    "space exploration",
    "renewable energy",
    "cybersecurity",
    "social media",
    "blockchain technology",
    "virtual reality",
    "quantum computing"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    object = random.choice(objects)
    headline = f"{subject} {action} {object}"
    print(f"\n" + headline +  "\n")

    user_input = input("Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break