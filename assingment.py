# Problem 01: Student Grade Manager

# (a) Take student name and number of subjects
student_name = input("Enter student name: ")

while True:
    num_subjects = int(input("Enter number of subjects (1-5): "))

    if 1 <= num_subjects <= 5:
        break
    else:
        print("Error: Number of subjects must be between 1 and 5.")

print(f"Welcome, {student_name}!")


# (b) Collect scores and validate them
scores = []

for i in range(num_subjects):
    while True:
        score = float(input(f"Enter score for subject {i + 1} (0-100): "))

        if 0 <= score <= 100:
            scores.append(score)
            break
        else:
            print("Error: Score must be between 0 and 100. Try again.")


# (c) Calculate total, average, highest, and lowest
def calculate_stats(scores):
    total_marks = sum(scores)
    average_score = total_marks / len(scores)
    highest_score = max(scores)
    lowest_score = min(scores)

    return total_marks, average_score, highest_score, lowest_score


# (d) Assign letter grade based on average
def assign_grade(average):
    if average >= 80:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 35:
        return "D"
    else:
        return "F"


# Calculate student result
total, average, highest, lowest = calculate_stats(scores)
grade = assign_grade(average)


# (e) Create list of passed subjects
passed_subjects = [score for score in scores if score >= 50]


# (f) Print formatted grade report
print("\n========== Grade Report ==========")
print(f"Student  : {student_name}")
print(f"Scores   : {scores}")
print(f"Total    : {total}")
print(f"Average  : {average:.2f}")
print(f"Highest  : {highest}  |  Lowest: {lowest}")
print(f"Grade    : {grade}")
print(f"Passed   : {len(passed_subjects)} out of {num_subjects} subjects")