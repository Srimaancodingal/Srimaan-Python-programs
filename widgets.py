from tkinter import *
from datetime import date
window = Tk()
window.title("Widgets for my first window")
window.geometry("400x400")

lbl = Label(text='Hey there', fg = 'white', bg = 'blue', height= 1, width= 300)
namelbl = Label(text='Enter name : ', fg = 'black', bg = 'white')
Name_Entry = Entry()

def display():
    name = Name_Entry.get()
    global message
    message = ("Welcome to the application \n today's date : ")
    greet = 'hello'+name+"\n"
    

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())
btn = Button(text='click me', fg = 'white', bg= 'black', height= 2, command= display)
text_box = Text(height=3)
lbl.pack()
namelbl.pack()
Name_Entry.pack()
btn.pack()
text_box.pack()
window.mainloop()

