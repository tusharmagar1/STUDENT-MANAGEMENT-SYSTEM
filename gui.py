from tkinter import *
from tkinter import messagebox, ttk
import database

# create table if not exists
database.connect_db()

root = Tk()
root.title("Student Management System")
root.geometry("800x550")
root.config(bg="#f4f4f4")

root.grid_rowconfigure(6, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)


# ================= Labels =================
Label(root, text="Roll No", bg="#ffffff").grid(row=0, column=0, padx=10, pady=5)
Label(root, text="Name", bg="#f4f4f4").grid(row=1, column=0, padx=10, pady=5)
Label(root, text="Course", bg="#f4f4f4").grid(row=2, column=0, padx=10, pady=5)
Label(root, text="Semester", bg="#f4f4f4").grid(row=3, column=0, padx=10, pady=5)
Label(root, text="Phone", bg="#f4f4f4").grid(row=4, column=0, padx=10, pady=5)

# ================= Entry fields =================
roll_var = StringVar()
name_var = StringVar()
course_var = StringVar()
semester_var = StringVar()
phone_var = StringVar()

Entry(root, textvariable=roll_var).grid(row=0, column=1)
Entry(root, textvariable=name_var).grid(row=1, column=1)
Entry(root, textvariable=course_var).grid(row=2, column=1)
Entry(root, textvariable=semester_var).grid(row=3, column=1)
Entry(root, textvariable=phone_var).grid(row=4, column=1)

# ================= Functions =================
def add():
    if roll_var.get() == "" or name_var.get() == "":
        messagebox.showerror("Error", "Roll No and Name required")
        return
    database.add_student(
        roll_var.get(),
        name_var.get(),
        course_var.get(),
        semester_var.get(),
        phone_var.get()
    )
    show_data()
    messagebox.showinfo("Success", "Student added successfully")

def show_data():
    table.delete(*table.get_children())
    records = database.get_students()
    for row in records:
        table.insert("", END, values=row)

def update():
    database.update_student(
        name_var.get(),
        course_var.get(),
        semester_var.get(),
        phone_var.get(),
        roll_var.get()
    )
    show_data()
    messagebox.showinfo("Success", "Student updated successfully")

def delete():
    database.delete_student(roll_var.get())
    show_data()
    messagebox.showinfo("Success", "Student deleted successfully")

# ================= Buttons Frame =================
btn_frame = Frame(root, bg="#f4f4f4")
btn_frame.grid(row=5, column=0, columnspan=3, pady=15)

Button(
    btn_frame, text="Add Student", bg="green", fg="white",
    width=15, command=add
).grid(row=0, column=0, padx=20)

Button(
    btn_frame, text="Update Student", bg="blue", fg="white",
    width=15, command=update
).grid(row=0, column=1, padx=20)

Button(
    btn_frame, text="Delete Student", bg="red", fg="white",
    width=15, command=delete
).grid(row=0, column=2, padx=20)

# ================= Table Frame (CENTER & BIG) =================

table_frame = Frame(root)
table_frame.grid(row=6, column=0, columnspan=3, padx=20, pady=20, sticky="nsew")

columns = ("Roll", "Name", "Course", "Semester", "Phone")
table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=130, anchor=CENTER)

table.pack(fill=BOTH, expand=True)

show_data()

root.mainloop()
