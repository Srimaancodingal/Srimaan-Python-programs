from tkinter import *
window = Tk()
window.geometry("400x300") 
window.title("Main window")

def display():
    top = Toplevel()
    top.geometry("180x100")
    top.title("This is a secondary window")
    l1 = Label(top, text="This is a top window")
    l1.pack()
    top.mainloop()

l = Label(window, text= "This is a main window")
btn = Button(window, text= 'Click', command= display)
l.pack()
btn.pack()
window.mainloop()
