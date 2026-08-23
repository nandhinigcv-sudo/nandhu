from tkinter import *

root = Tk()
root.title("Student Management System")
root.geometry("400x350")

# Title
title = Label(root, text="Student Management System",
              font=("Arial", 16, "bold"))
title.pack(pady=10)

# Name
Label(root, text="Student Name").pack()
name_entry = Entry(root, width=30)
name_entry.pack()

# Roll Number
Label(root, text="Roll Number").pack()
roll_entry = Entry(root, width=30)
roll_entry.pack()

# Department
Label(root, text="Department").pack()
dept_entry = Entry(root, width=30)
dept_entry.pack()

# Function
def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    dept = dept_entry.get()

    print("Student Added")
    print("Name:", name)
    print("Roll:", roll)
    print("Department:", dept)

    name_entry.delete(0, END)
    roll_entry.delete(0, END)
    dept_entry.delete(0, END)

# Button
Button(root,
       text="Add Student",
       command=add_student,
       bg="green",
       fg="white").pack(pady=15)

root.mainloop()
