from tkinter import *
window = Tk()
window.title("LOGIN APP")
window.geometry("400x400")

# FRAME 1
frame = Frame(master= window, height= 200, width= 350, bg= 'light blue')

# Labels
lbl1 = Label(master= frame , text= "FULL NAME", bg= 'white', fg= 'red', width= 12)
lbl2 = Label(master= frame , text= "EMAIL ID", bg= 'white', fg= 'red', width= 12)
lbl3 = Label(master= frame , text= "PASSWORD", bg= 'white', fg= 'red', width= 12)

nameentry = Entry(frame)
emailentry = Entry(frame)
passwordentry = Entry(frame, show='*')

# Displaying
def display():
    name = nameentry.get()
    greet = 'hey'+ name
    message = '\n. Congratulations! for your new account'
    textbox.insert(END, greet)
    textbox.insert(END, message)

# Textbox and button creation
textbox = Text(bg = 'gray', fg= 'black')
btn = Button(text= 'Create Account', bg= 'gray', command=display, fg='red')

# Packing and positioning 
frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
nameentry.place(x=150, y=20)

lbl2.place(x=20, y=80)
emailentry.place(x=150, y=80)

lbl3.place(x=20, y=150)
passwordentry.place(x=150, y=150)
btn.place(x=130, y=210)
textbox.place(y=250)

window.mainloop()