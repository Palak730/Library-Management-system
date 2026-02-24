  
from tkinter import *
from tkinter import messagebox
import mysql_connector as ms


issueTable = "books_issued"
bookTable = "books"


def deleteBook():

    bid = bookInfo1.get().strip()

    if bid == "":
        messagebox.showerror("Error", "Please enter Book ID")
        return

    try:
        cur = ms.con.cursor()

        # check if book exists
        cur.execute("SELECT * FROM books WHERE bid = %s", (bid,))
        result = cur.fetchone()

        if result is None:
            messagebox.showerror("Error", "Book ID does not exist")
            return

        # delete from issued table first
        cur.execute("DELETE FROM books_issued WHERE bid = %s", (bid,))

        # delete from books table
        cur.execute("DELETE FROM books WHERE bid = %s", (bid,))

        ms.con.commit()

        messagebox.showinfo("Success", "Book deleted successfully")

        root.destroy()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        print(e)


def delete():

    global bookInfo1, root

    root = Tk()
    root.title("Delete Book")
    root.geometry("500x300")
    root.configure(bg="#2c3e50")

    heading = Label(root, text="Delete Book", bg="#e74c3c", fg="white",
                    font=("Arial", 18, "bold"))
    heading.pack(fill=X, pady=10)

    frame = Frame(root, bg="#34495e", padx=20, pady=20)
    frame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.4)

    label = Label(frame, text="Enter Book ID:", bg="#34495e",
                  fg="white", font=("Arial", 12))
    label.grid(row=0, column=0, pady=10)

    bookInfo1 = Entry(frame, font=("Arial", 12))
    bookInfo1.grid(row=0, column=1, pady=10, padx=10)

    deleteBtn = Button(root, text="Delete", bg="#e74c3c", fg="white",
                       font=("Arial", 12, "bold"), command=deleteBook)
    deleteBtn.place(relx=0.2, rely=0.75, relwidth=0.25, height=40)

    quitBtn = Button(root, text="Quit", bg="#95a5a6", fg="white",
                     font=("Arial", 12, "bold"), command=root.destroy)
    quitBtn.place(relx=0.55, rely=0.75, relwidth=0.25, height=40)

    root.mainloop()