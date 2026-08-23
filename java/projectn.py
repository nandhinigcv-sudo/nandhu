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
