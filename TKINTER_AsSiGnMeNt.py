from tkinter import *
window = Tk()
window.geometry ("400x400")
window.title("My first tkinter assignment")
lbl = Label(text ="This app performs addition", fg= 'black', bg='white', height=1 , width=300 )
numlbl = Label(text='Num_1 please : ', fg= 'black', bg= 'white')
num2lbl = Label(text='Num_2 please : ', fg= 'black', bg= 'white')
num1_entry = Entry()
num2_entry = Entry()

result_lbl = Label(text="Result: ")
result_lbl.pack()

def add():
    num1 = int(num1_entry.get())
    num2 = int(num2_entry.get())
    
    result_lbl(text="Result: " + str(num1 + num2))
btn = Button(text='click me', fg = 'white', bg= 'black', height= 2, command= add)
lbl.pack()
numlbl.pack()
num2lbl.pack()
num1_entry.pack()
num2_entry.pack()
btn.pack()
window.mainloop()

