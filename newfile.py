from tkinter import *
from tkinter import messagebox

# List to store student data
students = []

# Functions
def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    course = course_entry.get()

    if name and roll and course:
        students.append({"Name": name, "Roll": roll, "Course": course})
        messagebox.showinfo("Success", "Student added successfully!")
        name_entry.delete(0, END)
        roll_entry.delete(0, END)
        course_entry.delete(0, END)
        show_students()
    else:
        messagebox.showwarning("Warning", "All fields are required!")

def show_students():
    result_text.delete(1.0, END)
    for i, s in enumerate(students):
        result_text.insert(END, f"{i+1}. {s['Name']} | {s['Roll']} | {s['Course']}\n")

def search_student():
    roll = search_entry.get()
    for s in students:
        if s["Roll"] == roll:
            result_text.delete(1.0, END)
            result_text.insert(END, f"Found:\nName: {s['Name']}\nRoll: {s['Roll']}\nCourse: {s['Course']}\n")
            return
    result_text.delete(1.0, END)
    result_text.insert(END, "Student not found.")

def delete_student():
    roll = search_entry.get()
    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            messagebox.showinfo("Deleted", "Student removed.")
            show_students()
            return
    messagebox.showerror("Error", "Student not found.")

# GUI Setup
root = Tk()
root.title("Student Management System")
root.geometry("500x500")

# Labels and Entry Fields
Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Roll No").pack()
roll_entry = Entry(root)
roll_entry.pack()

Label(root, text="Course").pack()
course_entry = Entry(root)
course_entry.pack()

Button(root, text="Add Student", command=add_student, bg="green", fg="white").pack(pady=5)

Label(root, text="Search/Delete by Roll No").pack()
search_entry = Entry(root)
search_entry.pack()

Button(root, text="Search Student", command=search_student, bg="blue", fg="white").pack(pady=2)
Button(root, text="Delete Student", command=delete_student, bg="red", fg="white").pack(pady=2)

Label(root, text="Student Records:").pack()
result_text = Text(root, height=10)
result_text.pack()

Button(root, text="Show All Students", command=show_students).pack(pady=5)

root.mainloop()