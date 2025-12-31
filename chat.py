import random

# Flashcards stored as question: answer
flashcards = {
    "What is the capital of France?": "paris",
    "What is 5 + 7?": "12",
    "Who wrote '1984'?": "george orwell",
    "What is the largest planet?": "jupiter"
}

correct = 0
incorrect = 0

questions = list(flashcards.keys())
random.shuffle(questions)

print("Flashcard Study App")
print("Type 'quit' to stop.\n")

for question in questions:
    user_answer = input(question + " ").strip().lower()

    if user_answer == "quit":
        break

    if user_answer == flashcards[question]:
        print("Correct!\n")
        correct += 1
    else:
        print(f"Incorrect. The answer is: {flashcards[question]}\n")
        incorrect += 1

print("Study Session Complete!")
print(f"Correct answers: {correct}")
print(f"Incorrect answers: {incorrect}")
print(f"Total questions answered: {correct + incorrect}")
