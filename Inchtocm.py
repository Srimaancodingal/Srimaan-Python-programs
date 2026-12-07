from tkinter import *
window = Tk()
window.title("Inch to cm")
window.geometry('400x400')

frame = Frame(master= window, height= 200, width= 350, bg= 'light blue')

lbl1 = Label(master= frame , text= "Name", bg= 'white', fg= 'red', width= 12)
lbl2 = Label(master= frame , text= "Length in Inches", bg= 'white', fg= 'red', width= 12)

name = Entry(frame)
lii = Entry(frame)


frame.place(x=20, y=20)
lbl1.place(x=10, y=10); name.place(x=150, y=10)
lbl2.place(x=10, y=40); lii.place(x=150, y=40)


textbox = Text(window, height=5, width=30)
textbox.place(x=50, y=200)

def display():
    
        linch = float(lii.get())
        cm = linch * 2.54
        textbox.insert(END, f"Result: {cm} cm\n")

btn = Button(window, text="Convert", command=display)
btn.place(x=150, y=150)



window.mainloop()