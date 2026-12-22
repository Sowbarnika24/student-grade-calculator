"""Student Grade Calculator
Takes a student's name and marks, then shows a grade with an encouraging message.
"""


def get_grade(marks):
    """Return (grade, message) for marks between 0 and 100."""
    if marks >= 90:
        return "A", "Outstanding! You're a star! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good job! A little more effort and you'll shine! 💪"
    elif marks >= 60:
        return "D", "You passed! Keep practising and you'll improve! 📚"
    else:
        return "F", "Don't give up! Every expert was once a beginner. You can do it! 🌱"


def get_name():
    """Keep asking until the name is not empty."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("❌ Name cannot be empty. Please try again.")


def get_marks():
    """Keep asking until the marks are a number from 0 to 100."""
    while True:
        text = input("Enter marks (0-100): ").strip()
        try:
            marks = float(text)
        except ValueError:
            print("❌ Please enter a number, for example 85.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("❌ Marks must be between 0 and 100.")


def show_result(name, marks, grade, message):
    """Print the result in a clear format."""
    shown = int(marks) if marks == int(marks) else marks
    print(f"\n📊 RESULT FOR {name.upper()}:")
    print(f"Marks: {shown}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


def main():
    name = get_name()
    marks = get_marks()
    grade, message = get_grade(marks)
    show_result(name, marks, grade, message)


if __name__ == "__main__":
    main()



