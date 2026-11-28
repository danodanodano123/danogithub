import random
import tkinter as tk

root=tk.Tk()
root.title("Roshambo")
welcome=tk.Label(root, text="Rock, paper, scissors! The first to reach 3 wins will win the whole game!")
welcome.pack()

userchoice=""
aichoice=""
choices=["rock", "paper", "scissors"]
result=""

def buttonpress(c):
    userchoice=c
    aichoice=random.choice(choices)
    if userchoice==aichoice:
        result="You tied!"
    elif userchoice=="rock" and aichoice=="scissors" or userchoice=="paper" and aichoice=="rock" or userchoice=="scissors" and aichoice=="paper":
        result="You won!"
    else:
        result="You lost!"
    aichoicedisplay.config(text=f"Computer chose: {aichoice} ")
    results.config(text=f"{result}")

rockb=tk.Button(root, text="Rock", command=lambda:buttonpress("rock"))
paperb=tk.Button(root, text="Paper", command=lambda:buttonpress("paper"))
scissorsb=tk.Button(root, text="Scissors", command=lambda:buttonpress("scissors"))
rockb.pack()
paperb.pack()
scissorsb.pack()

aichoicedisplay=tk.Label(root, text="")
results=tk.Label(root, text="")
aichoicedisplay.pack()
results.pack()

root.mainloop()