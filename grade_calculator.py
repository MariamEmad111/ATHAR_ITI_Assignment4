import math


def get_valid_mark(component_name, maximum_mark):
    while True:
        user_input = input(f"Enter {component_name} mark (0-{maximum_mark}): ")

        try:
            mark = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric mark.")
            continue

        if not math.isfinite(mark):
            print("Invalid input. Please enter a finite numeric mark.")
        elif mark < 0:
            print("Invalid input. Marks cannot be negative.")
        elif mark > maximum_mark:
            print(f"Invalid input. {component_name} cannot exceed {maximum_mark}.")
        else:
            return mark


def get_letter_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def main():
    assignment = get_valid_mark("Assignment", 20)
    quiz = get_valid_mark("Quiz", 10)
    final_exam = get_valid_mark("Final Exam", 70)

    total = assignment + quiz + final_exam
    percentage = total
    letter_grade = get_letter_grade(percentage)

    print(f"\nTotal mark: {total}/100")
    print(f"Percentage: {percentage}%")
    print(f"Letter grade: {letter_grade}")


if __name__ == "__main__":
    main()