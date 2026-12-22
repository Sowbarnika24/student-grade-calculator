# Student Grade Calculator

A Python program that takes a student's name and marks, then shows the grade with an encouraging message.

## Features
- Grading with `if-elif-else`
- Input validation: marks must be a number from 0 to 100
- `while` loops that ask again after invalid input
- Separate functions for each job
- A different encouraging message for every grade

## Grade rules
| Marks  | Grade |
|--------|-------|
| 90-100 | A |
| 80-89  | B |
| 70-79  | C |
| 60-69  | D |
| 0-59   | F |

## How to run
```
python grade_calculator.py
```

## Sample output
```
Enter student name: Priya
Enter marks (0-100): 85

📊 RESULT FOR PRIYA:
Marks: 85/100
Grade: B
Message: Very Good! Keep it up! 👍
```

## Project structure
```
grade_calculator.py   main program
test_cases.txt        tests and expected results
screenshots/          screenshots of the program running
```

## What I learned
- Writing conditions with `if-elif-else`
- Validating user input with `try/except` and `while` loops
- Splitting a program into functions