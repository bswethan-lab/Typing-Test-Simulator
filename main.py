import time
import random

# List of sentences
sentences = [
    "Success in life is not just about talent but about hard work, patience, and the willingness to keep improving every single day.",
    "Learning to code is like learning a new language where practice, consistency, and problem-solving skills help you become better over time.",
    "The secret to achieving your goals is staying focused, avoiding distractions, and putting in consistent effort even when things get difficult.",
    "Technology is changing the world rapidly, and those who continuously learn and adapt will always stay ahead in the future.",
    "Mistakes are an important part of learning because they help us understand what went wrong and how we can do better next time."
]

# Function to calculate accuracy
def calculate_accuracy(original, typed):
    correct = 0
    for i in range(min(len(original), len(typed))):
        if original[i] == typed[i]:
            correct += 1
    accuracy = (correct / len(original)) * 100
    return round(accuracy, 2)

# Function to calculate WPM
def calculate_wpm(typed, time_taken):
    words = len(typed) / 5
    minutes = time_taken / 60
    wpm = words / minutes
    return round(wpm, 2)

# Main program
def typing_test():
    while True:
        sentence = random.choice(sentences)
        
        print("\nType this sentence:")
        print(sentence)
        
        input("\nPress Enter when you're ready...")

        start_time = time.time()
        typed_text = input("\nStart typing:\n")
        end_time = time.time()

        time_taken = end_time - start_time

        accuracy = calculate_accuracy(sentence, typed_text)
        wpm = calculate_wpm(typed_text, time_taken)

        # Score system
        if wpm < 20:
            level = "Beginner"
        elif wpm < 40:
            level = "Average"
        else:
            level = "Pro"

        print("\n----- Result -----")
        print("Time taken:", round(time_taken, 2), "seconds")
        print("Speed:", wpm, "WPM")
        print("Accuracy:", accuracy, "%")
        print("Level:", level)

        choice = input("\nDo you want to try again? (yes/no): ").lower()
        if choice != "yes":
            print("Thank you for using Typing Speed Test!")
            break

# Run program
typing_test()
