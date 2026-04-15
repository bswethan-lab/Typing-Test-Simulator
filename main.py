import time
import random

# List of sentences
sentences = [
    "Python is very easy to learn",
    "Practice makes a person perfect",
    "Typing fast needs regular practice",
    "Never give up on your goals",
    "Consistency is the key to success"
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
