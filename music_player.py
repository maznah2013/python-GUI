from tkinter import *


root=Tk()
root.title("Music Player")
root.geometry("400x360")
root.configure(bg="#E6DDF5")


def play_song():
    selected_index=songs.curselection()
    if selected_index:
        selected_song=songs.get(selected_index)
        now_playing.config(text=(f"Now Playing: {selected_song}"))


title=Label(root,text="Music Player",bg="#E6DDF5",fg="#493568",font=("Arial",20,"bold"),)
title.pack(pady=20)


songs=Listbox(root,width=25,bg="white",fg="#493568",font=("Arial",15))
songs.pack(pady=10)

songs.insert(END,"Song 1")
songs.insert(END,"Song 2")
songs.insert(END,"Song 3")
songs.insert(END,"Song 4")
songs.insert(END,"Song 5")


play_button=Button(root,text="Play",bg="#B69AD8",fg="white",font=("Arial",15,"bold"),command=play_song)
play_button.pack(pady=15)


now_playing=Label(root,text=" ",bg="#E6DDF5",fg="#493568",font=("Arial",15))
now_playing.pack(pady=5)


root.mainloop()
