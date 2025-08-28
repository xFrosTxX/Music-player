import tkinter
import pygame
import os
from tkinter import filedialog


button_values=[
    []
]

color_dark_grey=("#A9A9A9")


#window setup
window = tkinter.Tk()
window.title("sastoSpotify")
window.resizable(False,False)
window.geometry("420x420")
icon_logo = tkinter.PhotoImage(file='images.png')
window.iconphoto(True,icon_logo)
window.config(background= color_dark_grey)

frame=tkinter.Frame(window,bg="black")

label=tkinter.Label(frame,text="Music Player",font=("Arial",45),background=color_dark_grey)
frame.pack()
label.pack()


#buttons

def play():
    pass

play_button= tkinter.Button(window,text="play")
play_button.place(x=180,y=300)
play_button.config(command=play)

next_button= tkinter.Button(window,text="next")
next_button.place(x=230,y=300)
next_button.config(command=play)

prev_button= tkinter.Button(window,text="prev")
prev_button.place(x=130,y=300)
prev_button.config(command=play)

#menu bar
menubar=tkinter.Menu(window)
window.config(menu=menubar)

def open_file():
    filepath=filedialog.askopenfilename(initialdir="D:\music player\Music-player\musics",filetypes=(("music files","*.mp3"),))
    file =open(filepath,'r')
    print(file.read())
    file.close()


    

fileMenu = tkinter.Menu(menubar,tearoff=0)
menubar.add_cascade(label="File",menu=fileMenu)
fileMenu.add_command(label="open",command=open_file)
fileMenu.add_command(label="save")
fileMenu.add_command(label="exit",command=quit)




window.mainloop()