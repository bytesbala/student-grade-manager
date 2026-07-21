
def studentGrade():
    while True:
        try:
            marks = float(input("Enter the total marks obtained: "))
            if marks < 0 or marks > 100:
                raise(ValueError("Total marks cannot be negative or greater than 100"))
            break
        except ValueError as e:
            #print(e)
            print("Please enter a valid number between 0 and 100 again.")
    
    if marks >= 90:
        print("Grade: A")

    elif marks >= 80:
        print("Grade: B")

    elif marks >= 70:
        print("Grade: C")

    elif marks >= 60:
        print("Grade: D")

    else:
        print("Grade: F")


while True:
    try:
        count = int(input("Enter the number of students: "))
        if count <= 0 or count > 10:
            print("Number of students cannot be negative, zero or more than 10. Please enter a valid integer.")
            continue
        break
    except ValueError:
        print("Invalid Input. Please enter a valid Integer.")

for i in range(count):
    print(f"Grade of the student {i+1}: ")
    studentGrade()


      