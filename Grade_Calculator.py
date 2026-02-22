print("Grade Calculator")
name = input("Enter Your Name : ")
RollNo = int(input("Enter Your Roll No: "))
mark = int(input("Enter Your Mark (0-100) : "))


def gradeDecider(mark):

    if 90 <= mark <= 100:
        print("Grade: A+")
        return "Outstanding Performance... Keep it up"

    elif 80 <= mark < 90:
        print("Grade: A")
        return "Excellent! Push yourself a bit harder"

    elif 70 <= mark < 80:
        print("Grade: B")
        return "Try to recognize your true potential"

    elif 60 <= mark < 70:
        print("Grade: B+")
        return "Figuring out mistakes is the first step towards success"

    elif 45 <= mark < 60:
        print("Grade: C")
        return "You are not seen trying... don't just study to pass"

    elif 33 <= mark < 45:
        print("Grade: D")
        return "You are walking on the edge of the sword"

    elif 0 <= mark < 33:
        print("Grade: F")
        return "You failed... Better luck next time"



if 0 <= mark <= 100:

    print("\nRESULT\n")
    print(f"Student Name: {name}")
    print(f"Roll No: {RollNo}")
    print(f"Marks Secured: {mark}/100")
    print("Remark:", gradeDecider(mark))

else:
    print("\n❌ Invalid Marks! Please enter marks between 0 and 100.")