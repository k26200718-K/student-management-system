students=[]
def get_vaild_marks():
    while True:
        try:
            marks=int(input("enter student marks:"))
            if 0<marks<=100:
                return marks
            print("marks must be between 0 and 100!")
        except ValueError:
            print("please enter a vaild number!")    
def add_student():
    name=input("Enter student name:")
    marks=int(input("Enter student marks:"))
    student={
        "name":name,
        "marks":marks
    }
    students.append(student)
def view_students():
    if not students:
        print("No students found!")
        return
    print("/n---student List---")
    for student in students:
        print(students,student["name"])    
        print(students,student["marks"])
def search_student():
    search_name=input("Enter student name to search:")
    found=False
    for student in students:
        if student["name"]== search_name:
            print(students,student["name"])
            print(students,student["marks"])
            found=True
            break
    if not found:
        print("student not found!")    
def update_student():
    update_name=input("Enter student name to update:")
    found=False
    for student in students:
        if student["name"]==update_name:
            new_marks=int(input("Enter new marks:"))
            student["marks"]=new_marks
            print("student updated successfully!")
            found=True
            break
    if not found:
        print("student not found!")    
def delete_student():
    delete_name=input("Enter student name to delete:")
    found=False
    for student in students:
        if student["name"]==delete_name:
            students.remove(student)
            print("student deleted successfully!")
            found=True
            break
    if not found:
        print("student not found!")   
def main():
    while True:
        print("/n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. ADD students")            
        print("2. View students")
        print("3. Search students")
        print("4. Update students") 
        print("5. Delete students")   
        print("6. Exit")
        choice = input("Enter your choice:")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invaild choice!")                
main()

                        