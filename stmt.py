students=[] # global list to store student records

def calculate_totalmarks(m1marks, m2marks, m3marks):
    return m1marks + m2marks + m3marks

def calculate_average(totalmarks):
    return totalmarks / 3

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

print("welcome to Student Management System")
while True:
    print("choose from the below options")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. Update Student")
    print("4. View Student")
    print("5. View All Students")
    print("6. Total Students")
    print("7. Exit")
    choice = int(input("enter your choice"))
    match choice:
        case 1:
            print("Add Student")
            rollno = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            email = input("Enter Email: ")
            m1marks=int(input("Enter m1 marks: "))
            m2marks=int(input("Enter m2 marks: "))
            m3marks=int(input("Enter m3 marks: "))
            totalmarks=calculate_totalmarks(m1marks, m2marks, m3marks)
            average=calculate_average(totalmarks)
            grade = calculate_grade(average)
            student = {"rollno": rollno, "name": name, "age": age, "email": email, "m1marks": m1marks, "m2marks": m2marks, "m3marks": m3marks, "totalmarks": totalmarks, "average": average, "grade": grade}
            students.append(student)
            print("Student added successfully!")
        case 2:
            print("Delete Student")
            rollno = int(input("Enter Roll Number: "))
            for student in students:
                if student["rollno"] == rollno:
                    students.remove(student)
                    print("Student deleted successfully!")
                    break
            else:
                print("Student not found")
        case 3:
            print("Update Student")
            rollno = int(input("Enter Roll Number: "))
            for student in students:
                if student["rollno"] == rollno:
                    name = input("Enter Name: ")
                    age = int(input("Enter Age: "))
                    email = input("Enter Email: ")
                    m1marks=int(input("Enter m1 marks: "))
                    m2marks=int(input("Enter m2 marks: "))
                    m3marks=int(input("Enter m3 marks: "))
                    totalmarks=calculate_totalmarks(m1marks, m2marks, m3marks)
                    average=calculate_average(totalmarks)
                    grade = calculate_grade(average)
                    student.update({"name": name, "age": age, "email": email, "m1marks": m1marks, "m2marks": m2marks, "m3marks": m3marks, "totalmarks": totalmarks, "average": average, "grade": grade})
                    print("Student updated successfully!")
                    break
        case 4:
            print("View Student")
            rollno = int(input("Enter Roll Number: "))
            for student in students:
                if student["rollno"] == rollno:
                    print(student)
                    break
            else:
                print("Student not found")
        case 5:
            print("View All Students")
            for student in students:
                print(student)
        case 6:
            print("Total Students")
            print(len(students))
        case 7:
            print("Exit")
            break
        case _:
            print("Invalid choice")