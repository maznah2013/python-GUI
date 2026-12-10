from tkinter import *

root=Tk()
root.configure(bg="#E08E79")
root.geometry("700x450")
root.title("party planner")


def add_name():
    listbox.insert(END,name_entry.get())
    name_entry.delete(0,END)

def delete_name():
    index=listbox.curselection()
    if index:
        listbox.delete(index)


title_lbl=Label(root, text="Party Planner",bg="#E08E79",fg="#774F38",font=("Arial",20))
title_lbl.pack()

name_entry=Entry(root,bg="#C5E0DC",fg="#774F38",font=("Arial",18))
name_entry.pack(pady=5)

add_btn=Button(root,text="ADD",bg="#C5E0DC",fg="#774F38",font=("Arial",18),command=add_name)
add_btn.pack(side=LEFT,padx=5,pady=5)

delete_btn=Button(root,text="DEL",bg="#C5E0DC",fg="#774F38",font=("Arial",18),command=delete_name)
delete_btn.pack(side=RIGHT,padx=5,pady=5)


frame=Frame(root)
frame.pack(side=RIGHT)

listbox=Listbox(frame,width=100,height=100,bg="#ECE5CE",fg="#774F38")
listbox.pack(side=LEFT,padx=5)

root.mainloop()