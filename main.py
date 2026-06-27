from tkinter import *
from tkinter import messagebox
import random

# Setting up Main Window
root = Tk()
root.title('Rock Paper Scissors Game')
root.configure(bg='pink')
root.geometry('650x400')

# Adding Labels in the Main Window
label1 = Label(
    root,
    text="Hey User! Welcome to Rock Paper Scissors Game.",
    bg='pink',
    font=('Arial', 14, 'bold')
)
label1.place(relx=0.5, y=150, anchor=CENTER)

# Function to display a messagebox and proceed to the game window
def msg():
    MsgBox = messagebox.showinfo(
        "Alert!", 
        "Are you ready to play the Rock Paper Scissors game?"
    )
    if MsgBox == 'ok':
        topwin()

# Function for opening the game window
def topwin():
    top = Toplevel()
    top.title("Game Screen")
    top.configure(bg='lavender')
    top.geometry('600x400+50+50')

    # Labels for UI
    label_title = Label(top, text="Choose Rock, Paper, or Scissors", bg='lavender', font=('Arial', 12, 'bold'))
    lbl_result = Label(top, text="Result: ", bg='lavender', font=('Arial', 12, 'bold'))
    
    # Display Labels for Choices
    lbl_user = Label(top, text="Your Choice: None", bg='lavender')
    lbl_comp = Label(top, text="Computer Choice: None", bg='lavender')

    # Game Logic Function
    def play(user_choice):
        choices = ["Rock", "Paper", "Scissors"]
        comp_choice = random.choice(choices)
        
        # Updating the choice labels
        lbl_user.config(text=f"Your Choice: {user_choice}")
        lbl_comp.config(text=f"Computer Choice: {comp_choice}")
        
        # Conditional statements to determine the winner
        if user_choice == comp_choice:
            lbl_result.config(text="Result: It's a Tie!", fg="orange")
        elif (user_choice == "Rock" and comp_choice == "Scissors") or \
             (user_choice == "Paper" and comp_choice == "Rock") or \
             (user_choice == "Scissors" and comp_choice == "Paper"):
            lbl_result.config(text="Result: You Win!", fg="green")
        else:
            lbl_result.config(text="Result: Computer Wins!", fg="red")

    # Creating Buttons for User Choices
    btn_rock = Button(top, text='Rock', command=lambda: play("Rock"), bg='brown', fg='white', width=10)
    btn_paper = Button(top, text='Paper', command=lambda: play("Paper"), bg='brown', fg='white', width=10)
    btn_scissors = Button(top, text='Scissors', command=lambda: play("Scissors"), bg='brown', fg='white', width=10)

    # Centering Widgets in the Top Window using .place()
    label_title.place(x=180, y=30)
    
    btn_rock.place(x=120, y=90)
    btn_paper.place(x=240, y=90)
    btn_scissors.place(x=360, y=90)
    
    lbl_user.place(x=220, y=170)
    lbl_comp.place(x=220, y=210)
    lbl_result.place(x=220, y=260)

    top.mainloop()

# Adding Button to the main window
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg='brown',
    fg='white'
)
button1.place(x=260, y=250)

root.mainloop()