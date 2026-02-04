import json
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = os.path.join(SCRIPT_DIR + "/data", "students.json")
#see the above line, it will create a path to data/students.json file

def load_students():
    try:
        with open(STUDENTS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_students(students):
    with open(STUDENTS_FILE, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):

    print("Enter student details")

    student_id =int(input("enter ID:"))
    name =input("enter name:")
    age =int(input("enter age:"))
    branch =input("enter branch:")
    phone_no =int(input("Enter no:"))

    student={
        "id":student_id,
        "name":name,
        "age":age,
        "branch":branch,
        "phone":phone_no
    }
    students.append(student)
    save_students(students)

    print("Student Info Updated successfully")
    
#write function name and push students
#Take the input
#declare a dictionary
#Add dict to list

def view_students(students):
    if not students:
        print("\nNo students found.")
        return

    print("\nStudent List:")
    for student in students:
        print(
            f"id: {student['id']}, "
            f"name: {student['name']}, "
            f"age: {student['age']}, "
            f"branch: {student['branch']}, "
            f"phone: {student['phone']}"
        )
#check whether students are present to display or not,if not students then print it and return back
#If students present,then run a for loop and print


#just take id as input and search in for loop ,if you got it then delete using remove  
def delete_student(students):
    search_id = int(input("Enter student ID to delete: "))

    for student in students:
        if student["id"] == search_id:
            students.remove(student)
            save_students(students)

            print("\nStudent deleted successfully.")
            return

    print("\nStudent not found.")

#for searching,take input as id and search in loop,now print everything
def search_student(students):
    search_id = int(input("Enter student ID: "))

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found:")
            print(
                f"ID: {student['id']}, "
                f"Name: {student['name']}, "
                f"Age: {student['age']}, "
                f"Branch: {student['branch']}, "
                f"Phone: {student['phone']}"
            )
            return

    print("\nStudent not found.")

#for updating,take id as input and search in loop,if found then take new inputs and update the values
def update_student(students):
    search_id = int(input("Enter student ID to update: "))

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found. Enter new details:")

            student["name"] = input("New name: ")
            student["age"] = int(input("New age: "))
            student["branch"] = input("New branch: ")
            student["phone"] = int(input("New phone: "))

            save_students(students)
            print("\nStudent updated successfully.")
            return

    print("\nStudent not found.")
      
