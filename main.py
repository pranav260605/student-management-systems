# It act as an interface like it shows all the available options and assigns tasks
from student_ops import add_student, view_students, delete_student, update_student 
from student_ops import load_students

students = load_students()
   #just import functions,create a empty list ,now run a while loop and ask choice ,acc to choice write code
  
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        update_student(students)
    elif choice == "4":
        delete_student(students)
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
