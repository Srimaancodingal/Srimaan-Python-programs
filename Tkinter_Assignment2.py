#setting up TKINTER
from tkinter import *
from datetime import date
window = Tk()
window.title("Age calculator app")
window.geometry("400x400")

#Frame 1
frame = Frame(master= window, height= 200, width= 350, bg= 'light blue')

# Labels
lbl1 = Label(master= frame , text= "NAME", bg= 'white', fg= 'red', width= 12)
lbl2 = Label(master= frame , text= "DATE OF BIRTH", bg= 'white', fg= 'red', width= 12)
lbl3 = Label(master= frame , text= "MONTH OF YEAR", bg= 'white', fg= 'red', width= 12)
lbl4 = Label(master= frame , text= "YEAR OF BIRTH", bg= 'white', fg= 'red', width= 12)

# Entries
nameentry = Entry(frame)
dobentry = Entry(frame)
mofentry = Entry(frame)
yobentry = Entry(frame)

# Displaying
def display():
    name = nameentry.get()
    yob = int(yobentry.get()) 
    age = 2026 - yob          
    textbox.insert(END, f"Hey {name}, your age is {age}. ")
#Textbox and button creation
textbox = Text(bg = 'gray', fg= 'black')
btn = Button(text= 'Find out age', bg= 'gray', command=display, fg='red')

# Labels and Entries
lbl1.place(x=20, y=20); nameentry.place(x=150, y=20)
lbl2.place(x=20, y=50); dobentry.place(x=150, y=50)
lbl3.place(x=20, y=80); mofentry.place(x=150, y=80)
lbl4.place(x=20, y=110); yobentry.place(x=150, y=110)
frame.place(x=10, y=10)

# Button and Textbox
btn.place(x=100, y=150)
textbox.place(x=50, y=200)

window.mainloop()


