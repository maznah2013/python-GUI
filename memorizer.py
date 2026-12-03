from tkinter import *
from tkinter.filedialog import*

root=Tk()
root.config(bg="white")
root.title("memorizer")


def add_item():
    listbox.insert(END,item_box.get())
    item_box.delete(0,END)

def delete_item():
    index=listbox.curselection()
    if index:
        listbox.delete(index)

def save_file():
    file=asksaveasfile(defaultextension=".txt")
    if file is not None:
        for item in listbox.get(0,END):
            print(item.strip(),file=file)
        listbox.delete(0,END)

def open_file():
    file=askopenfile(title="open file")
    if file is not None:
        listbox.delete(0,END)
        items=file.readlines()
        for item in items:
            listbox.insert(END,item.strip())

open_btn=Button(root,text="OPEN",bg="#83AF9B",fg="#FE4365",font=("Arial",18,"bold"),command=open_file)
open_btn.pack(side=LEFT,padx=5,pady=5)

delete_btn=Button(root,text="DELETE",bg="#83AF9B",fg="#FE4365",font=("Arial",18,"bold"),command=delete_item)
delete_btn.pack(side=RIGHT,padx=5,pady=5)

add_btn=Button(root,text="ADD",bg="#C8C8A9",fg="#FC9D9A",font=("Arial",18,"bold"),command=add_item)
add_btn.pack(padx=5,pady=5)

item_box=Entry(root,justify="center")
item_box.pack(padx=5,pady=5)

save_btn=Button(root,text="SAVE",bg="#C8C8A9",fg="#FC9D9A",font=("Arial",18,"bold"),command=save_file)
save_btn.pack(padx=5,pady=5)


frame=Frame(root)
frame.pack(side=RIGHT)

#CREATE LISTBOX AND SCROLLBAR

scrollbar=Scrollbar(frame,orient="vertical")
scrollbar.pack(side=RIGHT,fill=Y)

listbox=Listbox(frame,width=70,bg="#FC9D9A",fg="#FE4365",yscrollcommand=scrollbar.set)
listbox.pack(side=LEFT,padx=5)


for i in range(1,21):
    listbox.insert(END,f"list{i}")

scrollbar.config(command=listbox.yview)

root.mainloop()