from tkinter import *
import random
from tkinter import messagebox

root=Tk()
root.geometry("500x500+500+150")
root.configure(bg="#031634")
root.title("jumble word game")

answers=["letters","program","machine","school","pencil","laptop","fruits","cars","apple","message","write","mirror"]

words=["teelstr","mragrop","ecmainh","osolch","celinp","atoplp","sutfri","csar","elppa","smegesa","eritw","omrrri"]

num=random.randrange(0,len(answers),1)
score=0
q_count=0
s=""

score_lbl=Label(root)

def default():
    global num,words
    jumbled_lbl.config(text=words[num])

def reset():
    global num,words
    num=random.randrange(0,len(answers),1)
    jumbled_lbl.config(text=words[num])
    ans_box.delete(0,END)

def check_ans():
    global num,words,answers,score,q_count,s,score_lbl
    q_count=int(q_count)+1
    guess_ans=ans_box.get()
    if guess_ans==answers[num]:
        messagebox.showinfo("Congratulations!","Good job!")
        score=int(score)+1
    else:
        messagebox.showerror("Sorry","You are incorrect..")
    s=f"Score:{score}/{q_count}"
    score_lbl.forget()
    score_lbl=Label(root,text=s,bg="#031634",fg="#E8DDCB",font=("Verdana",20))
    score_lbl.pack(side=LEFT)
    reset()
    
heading_lbl=Label(root,text="WORD JUMBLE GAME",bg="#031634",fg="#E8DDCB",font=("Verdana",30,"bold"))
heading_lbl.pack(pady=5)

jumbled_lbl=Label(root,text="",bg="#031634",fg="#CDB380",font=("Verdana",20,"bold"))
jumbled_lbl.pack(pady=30,ipadx=10,ipady=10)

ans=StringVar()
ans_box=Entry(root,justify="center",font=("Arial",20),textvariable=ans)
ans_box.pack(ipadx=5,ipady=5)

check_btn=Button(root,text="CHECK",bg="#CDB380",fg="#033649",font=("Arial",20),width=10,command=check_ans)
check_btn.pack(pady=30)

reset_btn=Button(root,text="RESET",bg="#CDB380",fg="#033649",font=("Arial",20),width=10,command=reset)
reset_btn.pack()

default()
root.mainloop()