from tkinter import *
from tkinter import ttk, messagebox


def reset_form():
    code.set(0)
    name.set("")
    brand.set("")
    quantity.set(0)
    price.set(0)

def select_product(event):
    table_row= table.focus()
    selected=table.item(table_row)['values']
    code.set(selected[0])
    name.set(selected[1])
    brand.set(selected[2])
    quantity.set(selected[3])
    price.set(selected[4])

def save_click_func():
    product= {
        "code": code.get(),
        "name": name.get(),
        "brand": brand.get(),
        "quantity": quantity.get(),
        "price": price.get(),
    }
    #data validation
    #save to file/database
    messagebox.showinfo("Save",f"Saved Successfully!\n{product}")
    reset_form()
#افزودن داده جدید به تاپل یه صورت جدول
    table.insert("",END,values=tuple(product.values()))

def edit_click_func():
    pass

def remove_click_func():
    pass


window = Tk()
window.geometry("720x360")
window.title("Mobile Orders")
window.resizable(FALSE, FALSE)
#code
code=IntVar()
Label(window,text="Code").place(x=20,y=20)
Entry(window,textvariable=code).place(x=100,y=20)

#name
name=StringVar()
Label(window,text="Name").place(x=20,y=60)
Entry(window,textvariable=name).place(x=100,y=60)

#brand
brand=StringVar()
Label(window,text="Brand").place(x=20,y=100)
Entry(window,textvariable=brand).place(x=100,y=100)

#quantity
quantity=IntVar()
Label(window,text="Quantity").place(x=20,y=140)
Entry(window,textvariable=quantity).place(x=100,y=140)

#price
price=IntVar()
Label(window,text="Price").place(x=20,y=180)
Entry(window,textvariable=price).place(x=100,y=180)

#Buttons
Button(window,text="Save",command=save_click_func,width=6).place(x=20,y=300)
Button(window,text="Edit",command=edit_click_func,width=6).place(x=95,y=300)
Button(window,text="Remove",command=remove_click_func,width=6).place(x=170,y=300)

#table
table= ttk.Treeview(window,columns=["Code","Name","Brand","Quantity","Price"],height=12,show="headings")
table.place(x=260,y=60)

table.column("Code",width=70)
table.column("Name",width=100)
table.column("Brand",width=100)
table.column("Quantity",width=80)
table.column("Price",width=80)

table.heading("Code",text="Code")
table.heading("Name",text="Name")
table.heading("Brand",text="Brand")
table.heading("Quantity",text="Quantity")
table.heading("Price",text="Price")

table.bind("<<TreeviewSelect>>",select_product)



window.mainloop()