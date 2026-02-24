from tkinter import *
from tkinter import messagebox
import mysql_connector as ms  # Your mysql_connector.py should have `con = mysql.connector.connect(...)`

# Tables
issueTable = "books_issued"
bookTable = "books"

def issueBook():
    bid = bookInfo1.get().strip()
    sid = bookInfo2.get().strip()

    if bid == "" or sid == "":
        messagebox.showerror("Error", "Please fill both Book ID and Student ID")
        return

    try:
        cur = ms.con.cursor()

        # Check if book exists
        cur.execute("SELECT * FROM books WHERE bid=%s", (bid,))
        book = cur.fetchone()
        if book is None:
            messagebox.showerror("Error", f"Book ID {bid} does not exist")
            return

        # Check if book is already issued
        if book[3].lower() == "issued":
            messagebox.showinfo("Info", f"Book {bid} is already issued")
            return

        # Issue the book: insert into books_issued
        cur.execute("INSERT INTO books_issued (bid, issuedto) VALUES (%s, %s)", (bid, sid))
        # Update book status
        cur.execute("UPDATE books SET status='Issued' WHERE bid=%s", (bid,))
        ms.con.commit()

        messagebox.showinfo("Success", f"Book {bid} issued to Student {sid} successfully")
        root.destroy()  # Close window only after successful issue

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        print(e)

def issue():
    global bookInfo1, bookInfo2, root

    root = Tk()
    root.title("Issue Book")
    root.geometry("1020x735")
    root.resizable(False, False)

    # ---------------- Plain Background ----------------
    root.configure(bg="magenta")

    # Heading
    headingFrame = Frame(root, bg="yellow", bd=5)
    headingFrame.place(relx=0.25, rely=0.05, relwidth=0.5, relheight=0.12)
    headingLabel = Label(headingFrame, text="Issue Book", bg="black", fg="white", font=("Courier New", 20))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    # Entry Frame
    labelFrame = Frame(root, bg="#000000", bd=5)
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.4)

    # Book ID
    Label(labelFrame, text="Book ID:", bg="black", fg="white", font=("Arial", 12)).place(relx=0.05, rely=0.2)
    bookInfo1 = Entry(labelFrame, font=("Arial", 12))
    bookInfo1.place(relx=0.3, rely=0.2, relwidth=0.62)

    # Student ID
    Label(labelFrame, text="Student ID:", bg="black", fg="white", font=("Arial", 12)).place(relx=0.05, rely=0.5)
    bookInfo2 = Entry(labelFrame, font=("Arial", 12))
    bookInfo2.place(relx=0.3, rely=0.5, relwidth=0.62)

    # Buttons
    submitBtn = Button(root, text="ISSUE", bg="black", fg="white", font=("Courier New", 11), command=issueBook)
    submitBtn.place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)

    quitBtn = Button(root, text="QUIT", bg="black", fg="white", font=("Courier New", 11), command=root.destroy)
    quitBtn.place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    root.mainloop()

# Run issue window directly if needed
if __name__ == "__main__":
    issue()