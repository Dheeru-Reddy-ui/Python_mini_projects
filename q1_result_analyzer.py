def analyze_result(name, roll, marks):
    # Calculate the total and average marks
    total = sum(marks)
    average = total / len(marks)
    
    # Assign a grade based on the average
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"
        
    # Print the student's details and calculated metrics
    print(f"\nStudent: {name} (Roll: {roll})")
    print(f"Total: {total}, Average: {average}")
    print(f"Grade: {grade}")
    
    # Loop through marks to find subjects scored below 40
    below_40 = []
    for index, mark in enumerate(marks):
        if mark < 40:
            below_40.append(f"Subject {index + 1}")
            
    # Print the subjects below 40 if any exist
    if below_40:
        print(f"Subjects below 40: {', '.join(below_40)}")
    else:
        print("Subjects below 40: None")

if __name__ == "__main__":
    print("--- Student Result Analyzer ---")
    
    # Gather inputs dynamically instead of hardcoding
    try:
        student_name = input("Enter student's name: ")
        student_roll = int(input("Enter student's roll number: "))
        
        student_marks = []
        print("Enter marks for 5 subjects:")
        for i in range(5):
            mark = float(input(f"Subject {i+1} marks: "))
            student_marks.append(mark)
            
        # Call the analysis function
        analyze_result(student_name, student_roll, student_marks)
        
    except ValueError:
        print("\nError: Please enter a valid integer for the roll number and numbers/floats for the marks.")