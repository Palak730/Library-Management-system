
from tkinter import *
from tkinter import messagebox
import mysql_connector as sql


# ================= REGISTER BOOK FUNCTION =================
def RegisterBook():

    bid = bookInfo1.get().strip()
    title = bookInfo2.get().strip()
    author = bookInfo3.get().strip()
    status = "available"

    if bid == "" or title == "" or author == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        cur = sql.con.cursor()

        query = "INSERT INTO books (bid, title, author, status) VALUES (%s, %s, %s, %s)"
        values = (bid, title, author, status)

        cur.execute(query, values)
        sql.con.commit()

        messagebox.showinfo("Success", "Book added successfully")

        root.destroy()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        print(e)


# ================= ADD BOOK UI =================
def addBook():

    global bookInfo1, bookInfo2, bookInfo3, root

    root = Tk()
    root.title("Library Management System - Add Book")
    root.geometry("500x400")
    root.resizable(False, False)
    root.configure(bg="#2c3e50")


    # Heading
    heading = Label(
        root,
        text="Add New Book",
        bg="#1abc9c",
        fg="white",
        font=("Arial", 20, "bold"),
        pady=10
    )
    heading.pack(fill=X)


    # Frame
    frame = Frame(root, bg="#34495e", padx=20, pady=20)
    frame.place(relx=0.1, rely=0.2, relwidth=0.8, relheight=0.6)


    # Book ID
    Label(frame, text="Book ID", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=0, column=0, pady=10, sticky="w")
    bookInfo1 = Entry(frame, font=("Arial", 12))
    bookInfo1.grid(row=0, column=1, pady=10, padx=10)


    # Title
    Label(frame, text="Title", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=1, column=0, pady=10, sticky="w")
    bookInfo2 = Entry(frame, font=("Arial", 12))
    bookInfo2.grid(row=1, column=1, pady=10, padx=10)


    # Author
    Label(frame, text="Author", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=2, column=0, pady=10, sticky="w")
    bookInfo3 = Entry(frame, font=("Arial", 12))
    bookInfo3.grid(row=2, column=1, pady=10, padx=10)


    # Buttons
    submitBtn = Button(
        root,
        text="Add Book",
        bg="#27ae60",
        fg="white",
        font=("Arial", 12, "bold"),
        command=RegisterBook
    )
    submitBtn.place(relx=0.2, rely=0.85, relwidth=0.25, height=40)


    quitBtn = Button(
        root,
        text="Quit",
        bg="#e74c3c",
        fg="white",
        font=("Arial", 12, "bold"),
        command=root.destroy
    )
    quitBtn.place(relx=0.55, rely=0.85, relwidth=0.25, height=40)


    root.mainloop()