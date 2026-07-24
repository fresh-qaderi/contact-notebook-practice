from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from mod_notebook import *

def save_click():
    new_contact = {
    "name": name.get().title(),
    "family": family.get().title(),
    "status": status.get().title(),
    "number": number.get()
}
    if contact_adder(list_contact,new_contact):
        table.insert("", END, values=tuple(new_contact.values()))
        messagebox.showinfo("Save", "Contact Saved Successfully")
        name.set("")
        family.set("")
        status.set("Mobile")
        number.set("")
    else:
        messagebox.showerror("ERROR","This number is already taken!!!")

window = Tk()
window.title("E Notebook")
window.geometry("650x500")

Label(window,text="Name").place(x=20, y=20)
name=StringVar()
Entry(window,textvariable=name).place(x=80, y=20)

Label(window,text="Family").place(x=20,y=60)
family=StringVar()
Entry(window,textvariable=family).place(x=80,y=60)

Label(window,text="Status").place(x=20,y=100)
status=StringVar(value="Mobile")
ttk.Combobox(window,values=["Mobile","Work","Home","Email"],textvariable=status,state="readonly").place(x=80,y=100)

Label(window,text="Number").place(x=20,y=140)
number=StringVar()
Entry(window,textvariable=number).place(x=80,y=140)

table=ttk.Treeview(window,height=21,columns=[1,2,3,4],show="headings")
table.column(1,width=100)
table.column(2,width=100)
table.column(3,width=100)
table.column(4,width=100)

table.heading(1,text="Name")
table.heading(2,text="Family")
table.heading(3,text="Status")
table.heading(4,text="Number")

table.place(x=230, y=20, width=400)

Button(window,width=10,text="Save",
              bg="dark khaki",
              activebackground="gray64",
              command=save_click).place(x=80,y=440)

window.mainloop()
