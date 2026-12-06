from tkinter import *
window = Tk()
window.title("Event Handler")
window.geometry("400x400")

def handle_Keypress(event):
    print (event.char)
window.bind("<Key>", handle_Keypress)

def handle_click(event):
    print ("The button is pressed")
button = Button(text= 'Click Me', fg='black', bg='gray')
button.pack()

button.bind("<Button>", handle_click)
window.mainloop()