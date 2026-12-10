
from tkinter import *

window = Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.config(bg="light blue")

def check_strength():
    password = entry.get()
    length = len(password)

    if length <= 5:
        result.config(text="Weak", fg="red")

    elif length <= 8:
        result.config(text="Medium", fg="yellow")

    elif length <= 12:
        result.config(text="Strong", fg="light green")

    else:
        result.config(text="Very Strong", fg="dark green")


lbl1 = Label(window,text= 'Password Strength Checker', font= ('Arial', 16, 'bold'), bg= 'light blue')
lbl1.pack(pady=20)
lbl2 = Label(window, text= 'Enter Password',  font= ('Arial', 16, 'bold'), bg= 'light blue')
lbl2.pack(pady=10)
entry = Entry(window, show= "*",font= ('Arial', 16, 'bold'), bg= 'light blue')
entry.pack(pady=10)

btn = Button(window, text= 'Check strength', command= check_strength)
btn.pack(pady=15)

result = Label(window, text="",font=("Arial", 16, "bold"), bg="light blue")
result.pack(pady= 20)

window.mainloop()


