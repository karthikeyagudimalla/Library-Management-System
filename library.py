from tkinter import *
from tkinter import messagebox
from tkinter import scrolledtext


class Book:
    def __init__(self,name,author,Book_Id):
        self.name=name
        self.author=author
        self.Book_Id=Book_Id
        self.borrowed=False
class Library:
    def __init__(self):
        self.list_of_books=[]
        self.root=Tk()
        self.root.title("Library")
        self.canvas=Canvas(self.root,height=700,width=1000,bg="Black")
        self.canvas.pack()
        self.options()
        self.canvas.create_text(500,100,text="LIBRARY",font=("calibri(body)",30),fill="Red")

        self.root.mainloop()

    def options(self):
        self.add=Button(self.root,text="Add a Book",font=("Calibri",25),bg="Light Blue",fg="Black",command=self.on_add)
        self.add.pack()
        self.canvas.create_window(500,200,window=self.add)

        self.borrow=Button(self.root,text="Borrow a book",font=("Calibri",25),bg="light blue",fg="black",command=self.on_borrow)
        self.borrow.pack()
        self.canvas.create_window(500,300,window=self.borrow)

        self.return_book=Button(self.root,text="Return a book",font=("Calibri",25),bg="light blue",fg="black",command=self.on_return)
        self.return_book.pack()
        self.canvas.create_window(500,400,window=self.return_book)

        self.search=Button(self.root,text="Search for a book",font=("Calibri",25),bg="light blue",fg="black",command=self.on_search)
        self.search.pack()
        self.canvas.create_window(500,500,window=self.search)

        self.show=Button(self.root,text="Show all books",font=("Calibri",25),bg="light blue",fg="black",command=self.on_show)
        self.show.pack()
        self.canvas.create_window(500,600,window=self.show)
  

    def on_add(self):
        def on_submit():
            self.book_name=self.name_box.get()
            self.book_author=self.author_box.get()
            self.bookid=self.book_id_box.get()              
            if self.book_name and self.book_author and self.bookid:

                for i in self.list_of_books:
                    if i.Book_Id == self.bookid:
                        messagebox.showinfo("Status","Library already has this book")
                        self.add_root.destroy()
                        return

                self.book=Book(self.book_name,self.book_author,self.bookid)
                self.list_of_books.append(self.book)
                messagebox.showinfo("Status","Book added to the Library")
                self.add_root.destroy()
            
            else:
                messagebox.showwarning("Waring","Fill all the details")


        self.add_root=Toplevel(self.root)
        self.add_root.geometry("300x250")
        self.add_root.configure(bg="Black")
        self.add_root.title("Add a Book")

        self.name=Label(self.add_root,text="Enter the name of the book")
        self.name.pack(pady=5)
        self.name_box=Entry(self.add_root)
        self.name_box.pack(pady=5)
        self.author=Label(self.add_root,text="Enter the Author name ")
        self.author.pack(pady=5)
        self.author_box=Entry(self.add_root)
        self.author_box.pack(pady=5)
        self.book_id=Label(self.add_root,text="Enter the book ID")
        self.book_id.pack(pady=5)
        self.book_id_box=Entry(self.add_root)
        self.book_id_box.pack(pady=5)

        self.submit=Button(self.add_root,text="Submit",command=on_submit)
        self.submit.pack(pady=10)
   

    def on_borrow(self):

        def on_submit():
            self.bookid=self.Id_box.get()
            if self.bookid:
                for i in self.list_of_books:
                    if i.Book_Id==self.bookid:
                        if i.borrowed==False:
                            messagebox.showinfo("Status","Successful")
                            i.borrowed=True
                            self.brw_root.destroy()
                            return
                        elif i.borrowed==True:
                            messagebox.showinfo("Status","Book not available")
                            self.brw_root.destroy()
                            return

                messagebox.showinfo("Status","No such book exists in the library")
                self.brw_root.destroy()
                return
            else:
                messagebox.showwarning("Warning","Enter the book Id")
                self.brw_root.destroy()


        self.brw_root=Toplevel(self.root)
        self.brw_root.title("Borrow a book")
        self.brw_root.geometry("300x250")
        self.brw_root.configure(bg="black")
        self.Id=Label(self.brw_root,text="Enter the Book Id")
        self.Id.pack(pady=20)
        self.Id_box=Entry(self.brw_root)
        self.Id_box.pack(pady=5)

        self.submit=Button(self.brw_root,text="Sumbit",command=on_submit)
        self.submit.pack(pady=10)


    def on_return(self):
        def on_submit():
            self.bookid=self.Id_box.get()
            if self.bookid:
                for i in self.list_of_books:
                    if i.Book_Id==self.bookid:
                        if i.borrowed==True:
                            messagebox.showinfo("Status","Successful")
                            i.borrowed=False
                            self.rtn_root.destroy()
                            return
                        elif i.borrowed==False:
                            messagebox.showinfo("Status","Book is already in the library")
                            self.rtn_root.destroy()
                            return
                        
                messagebox.showinfo("Status","No such book exists in the library")
                self.rtn_root.destroy()
                return
            else:
                messagebox.showwarning("Warning","Enter the book Id")
                self.rtn_root.destroy()

        self.rtn_root=Toplevel(self.root)
        self.rtn_root.title("Return a book")
        self.rtn_root.geometry("300x250")
        self.rtn_root.configure(bg="black")
        self.Id=Label(self.rtn_root,text="Enter the Book Id")
        self.Id.pack(pady=20)
        self.Id_box=Entry(self.rtn_root)
        self.Id_box.pack(pady=5)

        self.submit=Button(self.rtn_root,text="Sumbit",command=on_submit)
        self.submit.pack(pady=10)


    def on_search(self):

        def on_submit():
            self.bookid=self.Id_box.get()
            if self.bookid:
                for i in self.list_of_books:
                    if i.Book_Id==self.bookid:
                        self.Bookid.destroy()
                        self.Id_box.destroy()
                        self.submit.destroy()
                        self.details=Label(self.search_root,text=f"Bookname: {i.name}\nAuthor: {i.author}\nBook ID: {i.Book_Id}",font=("Calibri",24),bg="Black",fg="White")
                        self.details.pack(pady=30)
                        return
                
                messagebox.showinfo("Status","Book not available in the library")
                self.search_root.destroy()
                return
            else:
                messagebox.showinfo("Status","Fill the details")
                

        self.search_root=Toplevel(self.root)
        self.search_root.title("Search a book")
        self.search_root.geometry("300x250")
        self.search_root.configure(bg="black")

        self.Bookid=Label(self.search_root,text="Enter the bookid to search")
        self.Bookid.pack(pady=10)

        self.Id_box=Entry(self.search_root)
        self.Id_box.pack(pady=5)

        self.submit=Button(self.search_root,text="Submit",command=on_submit)
        self.submit.pack(pady=10)


    def on_show(self):
        self.show_root=Toplevel(self.root)
        self.show_root.title("List of books in library")
        self.display=scrolledtext.ScrolledText(self.show_root,wrap="word",state="normal",height=20,bg="Black")
        self.display.pack(fill="both",expand=True)
        self.display.tag_config("data",foreground="White")

        for i in self.list_of_books:
            self.display.insert(END,f"Name: {i.name}\nAuthor: {i.author}\nBook ID: {i.Book_Id}\n\n","data")

        self.display.config(state="disabled")


lib=Library()