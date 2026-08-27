FILE_NAME = "questions.txt"


# -----------------------------------------
# LOAD QUESTIONS FROM FILE
# -----------------------------------------

def load_questions():

    questions = []

    try:
        with open(FILE_NAME, "r") as file:

            for line in file:

                line = line.strip()

                if line == "":
                    continue

                data = line.split("|")

                question = {
                    "question": data[0],
                    "A": data[1],
                    "B": data[2],
                    "C": data[3],
                    "D": data[4],
                    "answer": data[5]
                }

                questions.append(question)

    except FileNotFoundError:

        print("Question file not found.")

    return questions


# -----------------------------------------
# START QUIZ
# -----------------------------------------

def start_quiz(questions):

    if len(questions) == 0:

        print("\nNo questions available.")
        return

    score = 0

    print("\n===================================")
    print("          PYTHON QUIZ")
    print("===================================")

    for number, question in enumerate(questions, start=1):

        print("\nQuestion", number)
        print("-----------------------------")

        print(question["question"])

        print("A.", question["A"])
        print("B.", question["B"])
        print("C.", question["C"])
        print("D.", question["D"])

        while True:

            answer = input("\nEnter your answer (A/B/C/D): ")

            answer = answer.upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Invalid answer! Please enter A, B, C or D.")

        if answer == question["answer"]:

            print("Correct! ✅")
            score += 1

        else:

            print("Wrong! ❌")
            print("Correct answer:", question["answer"])

    # -------------------------------------
    # RESULT
    # -------------------------------------

    total = len(questions)

    percentage = (score / total) * 100

    print("\n===================================")
    print("           QUIZ RESULT")
    print("===================================")

    print("Total Questions :", total)
    print("Correct Answers :", score)
    print("Wrong Answers   :", total - score)
    print("Percentage      :", round(percentage, 2), "%")

    if percentage >= 90:

        print("Grade           : A+")

    elif percentage >= 80:

        print("Grade           : A")

    elif percentage >= 70:

        print("Grade           : B")

    elif percentage >= 60:

        print("Grade           : C")

    elif percentage >= 50:

        print("Grade           : D")

    else:

        print("Grade           : F")

    print("===================================")


# -----------------------------------------
# ADD QUESTION
# -----------------------------------------

def add_question(questions):

    print("\n========== ADD QUESTION ==========")

    question_text = input("Enter question: ")

    option_a = input("Enter option A: ")
    option_b = input("Enter option B: ")
    option_c = input("Enter option C: ")
    option_d = input("Enter option D: ")

    while True:

        answer = input("Enter correct answer (A/B/C/D): ")

        answer = answer.upper()

        if answer in ["A", "B", "C", "D"]:
            break

        print("Invalid answer.")

    question = {
        "question": question_text,
        "A": option_a,
        "B": option_b,
        "C": option_c,
        "D": option_d,
        "answer": answer
    }

    questions.append(question)

    save_questions(questions)

    print("\nQuestion added successfully! ✅")


# -----------------------------------------
# SAVE QUESTIONS
# -----------------------------------------

def save_questions(questions):

    with open(FILE_NAME, "w") as file:

        for question in questions:

            file.write(
                f"{question['question']}|"
                f"{question['A']}|"
                f"{question['B']}|"
                f"{question['C']}|"
                f"{question['D']}|"
                f"{question['answer']}\n"
            )


# -----------------------------------------
# MAIN MENU
# -----------------------------------------

def main():

    questions = load_questions()

    while True:

        print("\n")
        print("===================================")
        print("          QUIZ APPLICATION")
        print("===================================")

        print("1. Start Quiz")
        print("2. Add Question")
        print("3. View Question Count")
        print("4. Exit")

        print("===================================")

        try:

            choice = int(input("Enter your choice: "))

            if choice == 1:

                start_quiz(questions)

            elif choice == 2:

                add_question(questions)

            elif choice == 3:

                print(
                    "\nTotal Questions:",
                    len(questions)
                )

            elif choice == 4:

                print("\nThank you for using Quiz Application! 👋")
                break

            else:

                print("Please choose between 1 and 4.")

        except ValueError:

            print("Please enter a valid number.")


# -----------------------------------------
# PROGRAM START
# -----------------------------------------

main()