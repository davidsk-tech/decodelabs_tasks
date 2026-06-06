import random

print("=== Welcome to The General Knowledge Quiz ===")
print("Answer the following questions to test your skills.")
print("Type 'hint' if you want a clue for a question.\n")

questions = [
    {
        "category": "Geography",
        "question": "What is the capital city of France?",
        "answers": ["paris"],
        "hint": "This city is known as the City of Light."
    },
    {
        "category": "Science",
        "question": "Which planet is known as the Red Planet?",
        "answers": ["mars"],
        "hint": "It is the fourth planet from the Sun."
    },
    {
        "category": "History",
        "question": "Who was the first President of the United States?",
        "answers": ["george washington", "washington"],
        "hint": "His face appears on the one-dollar bill."
    },
    {
        "category": "Math",
        "question": "How many sides does a hexagon have?",
        "answers": ["6", "six"],
        "hint": "This shape has one more side than a pentagon."
    },
    {
        "category": "Entertainment",
        "question": "In the movie title 'Back to the Future', what year does Marty McFly travel to?",
        "answers": ["1955"],
        "hint": "It is in the middle of the 20th century."
    },
    {
        "category": "Nature",
        "question": "What gas do plants absorb from the air during photosynthesis?",
        "answers": ["carbon dioxide", "co2"],
        "hint": "Its chemical formula is CO2."
    },
    {
        "category": "Language",
        "question": "What is the Spanish word for 'hello'?",
        "answers": ["hola"],
        "hint": "It starts with an H and is used as a greeting."
    }
]

random.shuffle(questions)
score = 0
question_count = 5
selected_questions = questions[:question_count]

for index, item in enumerate(selected_questions, start=1):
    print(f"Question {index} ({item['category']}): {item['question']}")
    answer = input("Your answer: ").strip().lower()

    if answer == "hint":
        print(f"💡 Hint: {item['hint']}")
        answer = input("Your answer: ").strip().lower()

    if answer in item["answers"]:
        print("✅ Correct! +1 point.")
        score += 1
    else:
        correct_answer = item["answers"][0].title()
        print(f"❌ Incorrect. The correct answer was {correct_answer}.")

    print(f"Current Score: {score}/{index}\n" + "-" * 40 + "\n")

print("=== QUIZ COMPLETED ===")
print(f"🏁 Final Score: {score} out of {question_count}")

if score == question_count:
    print("🌟 Perfect score! You really know your stuff.")
elif score >= question_count - 1:
    print("🎉 Great job! You're almost perfect.")
elif score >= question_count // 2:
    print("🙂 Nice effort! Keep practicing and you'll improve.")
else:
    print("🤔 Good try! Learn more and play again to build your score.")