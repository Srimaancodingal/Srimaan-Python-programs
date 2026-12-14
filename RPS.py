from tkinter import *
import random
root = Tk()
root.title("Rock Paper Scissor Game")
root.geometry("400x400")
root.configure(bg= '#000000')

frame = Frame(master= root, height= 200, width= 350, bg= '#000000')

lbl1 = Label(master= frame , text= "GUESS", bg= '#FF00FF',  width= 12)


player_choice = ""
def select_rock():
    global player_choice
    player_choice = "ROCK"

def select_paper():
    
    global player_choice
    player_choice = "PAPER"

def select_scissors():
    global player_choice
    player_choice = "SCISSORS"

def restart_game():
    global player_choice
    player_choice = ""
    result_box.delete("1.0", END)

def game_play():
   options = ['ROCK', 'PAPER', 'SCISSORS']
   cmove = random.choice(options)
   if player_choice == cmove:
        result_box.insert(END, "It's a tie!")
   elif (player_choice == "ROCK" and cmove == "SCISSORS") or \
    (player_choice == "PAPER" and cmove == "ROCK") or \
     (player_choice == "SCISSORS" and cmove == "PAPER"):
     result_box.insert(END, "YOU WON!")
   else:
        result_box.insert(END, "COMPUTER WINS!")

btn_rock = Button(text='Rock', bg='#00FFFF', command=select_rock)
btn_Paper = Button(text='Paper', bg='#00FFFF', command=select_paper)
btn_Scissors = Button(text='Scissors', bg='#00FFFF', command=select_scissors)
rst_btn = Button(text= 'Restart', bg= '#00ffff', command= restart_game)
btn_pick = Button(text='Pick', bg='#00ffff', command=game_play)
result_box = Text(root, height=5, width=40)

btn_rock.place(x=50, y=100)
btn_Paper.place(x=150, y=100)
btn_Scissors.place(x=250, y=100)
rst_btn.place(x=160, y=330)
btn_pick.place(x=150, y=150)
result_box.place(x=50, y=200)
frame.place(x=25, y=20)
lbl1.pack()

root.mainloop()
 
