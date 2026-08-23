from tkinter import *

# Create Window
root = Tk()
root.title("Student Management System")
root.geometry("450x450")

# Student List
students = []

# Function to Add Student
def add_student():
    name = name_entry.get().strip()
    roll = roll_entry.get().strip()
    dept = dept_entry.get().strip()

    if name == "" or roll == "" or dept == "":
        status.config(text="Please fill all fields!", fg="red")
        return

    students.append([name, roll, dept])

    student_list.insert(END, f"{name} | {roll} | {dept}")

    name_entry.delete(0, END)
    roll_entry.delete(0, END)
    dept_entry.delete(0, END)

    status.config(text="Student Added Successfully!", fg="green")
Button(root,
       text="Search Student",
       command=search_student,
       bg="blue",
       fg="white",
       width=15).pack(pady=5)
def search_student():
    search_name = name_entry.get().strip()

    if search_name == "":
        status.config(text="Enter Student Name to Search!", fg="red")
        return

    found = False

    for student in students:
        if student[0].lower() == search_name.lower():
            status.config(
                text=f"Found: {student[0]} | {student[1]} | {student[2]}",
                fg="blue"
            )
            found = True
            break

    if not found:
        status.config(text="Student Not Found!", fg="red")
def delete_student():
    selected = student_list.curselection()

    if not selected:
        status.config(text="Please select a student!", fg="red")
        return

    index = selected[0]

    students.pop(index)
    student_list.delete(index)

    status.config(text="Student Deleted Successfully!", fg="green")


# Title
Label(root,
      text="Student Management System",
      font=("Arial", 16, "bold")).pack(pady=10)

# Name
Label(root, text="Student Name").pack()
name_entry = Entry(root, width=35)
name_entry.pack()

# Roll
Label(root, text="Roll Number").pack()
roll_entry = Entry(root, width=35)
roll_entry.pack()

# Department
Label(root, text="Department").pack()
dept_entry = Entry(root, width=35)
dept_entry.pack()

# Add Button
Button(root,
       text="Add Student",
       command=add_student,
       bg="green",
       fg="white",
       width=15).pack(pady=10)
Button(root,
       text="Search Student",
       command=search_student,
       bg="blue",
       fg="white",
       width=15).pack(pady=5)

# Status
status = Label(root, text="")
status.pack()

# Student List Title
Label(root,
      text="Student List",
      font=("Arial", 12, "bold")).pack(pady=5)

# Listbox
student_list = Listbox(root, width=50, height=10)
student_list.pack()

root.mainloop()
