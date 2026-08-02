from models import Student
from models import Teacher
from models import Person
from utils import input_int
students = []
Teachers = []
persons = students + Teachers

while True :
    print('''
===== COLLEGE ERP =====

1 Add Student

2 Add Teacher

3 Display All

4 Search Student

5 Update Marks

6 delete Student

7 Total Students

8 Exit''')
    try:
        op = int(input("enter the operation number : "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if op == 1:
        roll =  input_int("Roll : ")
        name = input("Name: ")
        age = input_int("Age: ")
        branch = input("Branch: ")
        marks = input_int("Marks: ")
        std = Student(roll,name,age,branch,marks)
        students.append(std)
    elif op == 2:
        name = input("Name: ")
        age = input_int("Age: ")
        emp_id = input("emp id :")
        subject = input("subject : ")
        try:
            salary = float(input("salary : "))
        except ValueError:
            print("Invalid input. Please enter a valid salary.")
            continue
        teacher = Teacher(name,age,emp_id,subject,salary)
        Teachers.append(teacher)

    elif op == 3:
        found = False
        for person in persons:
            person.display()
            found = True
            print("============================")
        if not found:
            print("No persons found.")
        # print("------Students--------")
        # for std in students:
        #     std.display()
        #     print("============================")
        #     found = True
        # if not found:
        #     print("No students found.")

        # print("------Teachers or staff--------")
        # for teacher in Teachers:
        #     teacher.display()
    elif op == 4:
        found = False
        rn = input_int("enter the roll no : ")
        for std in students:
            if std.roll == rn:
                std.display()
                found = True
        if not found:
            print("Student not exists")
        
        
    elif op == 5:
        found = False
        rn = input_int("enter the roll no to update marks : ")
        for std in students:
            if std.roll == rn:
                nm = input_int("enter the updated marks : ")
                std.set_marks(nm)
                found = True
                print("marks updates successfully")
                break
        if not found:
            print("Student Not Found")
    elif op == 6:
        rn = input_int("enter the roll no : ")
        found = False
        for std in students:
            if std.roll == rn:
                students.remove(std)
                print("Student Deleted Successfully")
                found = True
        if not found:
            print("Student Not Found")
        
    elif op == 7:
        print(f"total studens : {len(students)}")


    elif op == 8:
        print("have a good day !!")
        break
    else:
        print("enter the valide sr no")


people = []

people.append(Student(101,"sartha",18,"cs",77))
people.append(Teacher("cwh",25,777,"python",487122))

for person in people:
    person.display()