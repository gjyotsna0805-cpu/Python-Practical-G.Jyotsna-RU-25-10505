
# Immutable Student Gradebook Analytics

# Accept number of students
n = int(input("Enter number of students: "))

if n <= 0:
    print("Please enter a valid number of students.")

else:
    students = ()

    # Accept student details
    for i in range(n):
        print("\nEnter details for Student", i + 1)

        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")

        marks = ()

        for j in range(4):
            mark = float(input("Enter marks for Subject " + str(j + 1) + ": "))

            while mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                mark = float(input("Enter marks again: "))

            marks += (mark,)

        # Packing student details into a tuple
        student = (roll_no, name, marks)

        students += (student,)

    print("\n========== STUDENT GRADEBOOK ==========")

    results = ()

    # Calculate total, percentage and grade
    for student in students:

        roll_no, name, marks = student

        total = sum(marks)
        percentage = total / 4

        if percentage >= 90:
            grade = "A"
        elif percentage >= 75:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        result = (roll_no, name, total, percentage, grade)

        results += (result,)

        print("\nRoll Number :", roll_no)
        print("Name        :", name)
        print("Marks       :", marks)
        print("Total       :", total)
        print("Percentage  : {:.2f}%".format(percentage))
        print("Grade       :", grade)

    # Class topper and lowest scorer
    topper = results[0]
    lowest = results[0]

    for result in results:
        if result[3] > topper[3]:
            topper = result

        if result[3] < lowest[3]:
            lowest = result

    print("\n========== CLASS PERFORMANCE ==========")

    print("Class Topper:", topper[1])
    print("Topper Percentage: {:.2f}%".format(topper[3]))

    print("Lowest Scorer:", lowest[1])
    print("Lowest Percentage: {:.2f}%".format(lowest[3]))

    # Subject-wise averages
    subject_totals = [0, 0, 0, 0]

    for student in students:
        roll_no, name, marks = student

        for j in range(4):
            subject_totals[j] += marks[j]

    print("\n========== SUBJECT-WISE AVERAGES ==========")

    for j in range(4):
        average = subject_totals[j] / n
        print("Subject", j + 1, "Average: {:.2f}".format(average))

    # Count students passing all subjects
    pass_count = 0

    for student in students:
        roll_no, name, marks = student

        passed = True

        for mark in marks:
            if mark < 40:
                passed = False
                break

        if passed:
            pass_count += 1

    print("\nStudents passing all subjects:", pass_count)

    # Sort students by percentage (descending order)
    ranked = tuple(sorted(results, key=lambda x: x[3], reverse=True))

    print("\n========== STUDENT RANKING ==========")

    for i, result in enumerate(ranked, start=1):
        print("Rank {}: {} - {:.2f}%".format(
            i, result[1], result[3]
        ))

    print("\nRanked Names Tuple:")

    ranked_names = tuple(result[1] for result in ranked)

    print(ranked_names)
