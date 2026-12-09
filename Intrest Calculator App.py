from tkinter import *
window = Tk()
window.title("Intrest Calculator app")
window.geometry("400x400")

frame = Frame(master= window, height= 200, width= 350, bg= 'light blue')
frame.place(x=20, y=20)
lbl1 = Label(master= frame , text= "Principal Amount", bg= 'white', fg= 'red', width= 12)
lbl2 = Label(master= frame , text= "Tenure", bg= 'white', fg= 'red', width= 12)
lbl3 = Label(master= frame, text= 'Intrest %', bg= 'white', fg= 'red', width= 12)
PA = Entry(frame)
TIY = Entry(frame)
I = Entry(frame)
lbl1.place(x=10, y=10);  PA.place(x=150, y=10)
lbl2.place(x=10, y=40);  TIY.place(x=150, y=40)
lbl3.place(x=10, y=70);  I.place(x=150, y=70)



def display():
    Principal_Amount = int(PA.get())
    Time_in_Years = int(TIY.get())
    Intrest = int(I.get())
    Rate_of_intrest = (Principal_Amount * Time_in_Years * Intrest)/100
    textbox.insert(END, f"Result is {Rate_of_intrest} Rate of intrest \n")

textbox = Text(window, height=5, width=30)
btn = Button(window, text= 'RATE OF INTREST', command= display)
btn.place(x=120, y=240)
textbox.place(x=50, y=280)


window.mainloop()


