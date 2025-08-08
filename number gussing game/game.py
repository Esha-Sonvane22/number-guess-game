from tkinter import *
from random import randint

root = Tk()
root.title("🎯 Guess The Number")
root.geometry("500x500")
root.config(bg="#121212")  # Dark modern background

# Variables
gussnumber = StringVar()  # StringVar so it starts empty
random_number = randint(1, 100)
score = 100
chances = 20

# Function to check guess
def check():
    global score, chances
    try:
        guess = int(gussnumber.get())
    except ValueError:
        hint_label.config(text="⚠ Please enter a valid number!", fg="#ff6b6b")
        return
    
    if chances > 0:
        if guess == random_number:
            hint_label.config(text="🎉 Correct! You won!", fg="#4caf50")
            disable_game()
        elif guess < random_number:
            hint_label.config(text="⬆ Try a higher number", fg="#ffca28")
            score -= 1
            chances -= 1
        else:
            hint_label.config(text="⬇ Try a lower number", fg="#ff7043")
            score -= 1
            chances -= 1
        
        score_label.config(text=f"Score: {score}")
        chances_label.config(text=f"Chances Left: {chances}") #config helps update the label
        
        if chances == 0 and guess != random_number:
            hint_label.config(text=f"❌ Game Over! Number was {random_number}", fg="#e53935")
            disable_game()

# Disable game on win/loss
def disable_game():
    submit_button.config(state=DISABLED)
    entry.config(state=DISABLED)
    play_again_btn.grid(row=6, column=1, pady=15)

# Restart game
def restart_game():
    global score, chances, random_number #global to modify these variables
    score = 100
    chances = 20
    random_number = randint(1, 100)
    score_label.config(text=f"Score: {score}")
    chances_label.config(text=f"Chances Left: {chances}")
    hint_label.config(text="💡 Start guessing!", fg="#ffffff")
    submit_button.config(state=NORMAL)
    entry.config(state=NORMAL)
    gussnumber.set("")  # clear entry
    play_again_btn.grid_forget()

# Centering layout
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)

# Title
title_label = Label(root, text="🎯 Guess The Number (1-100)",
                   font=("Helvetica", 22, "bold"),
                   bg="#121212", fg="#ff9800")
title_label.grid(row=0, column=1, pady=20)

# Entry
entry = Entry(root, font=("Helvetica", 20),
              bg="#ffffff", fg="#000000",
              textvariable=gussnumber, justify="center", relief=FLAT)
entry.grid(row=1, column=1, pady=5)

# Submit button
submit_button = Button(root, text="Submit Guess", font=("Helvetica", 18, "bold"),
                       bg="#4caf50", fg="white", relief=FLAT, padx=10, pady=5,
                       command=check)
submit_button.grid(row=2, column=1, pady=15)

# Hint label
hint_label = Label(root, text="💡 Start guessing!",
                   font=("Helvetica", 18), bg="#121212", fg="white")
hint_label.grid(row=3, column=1, pady=10)

# Score label
score_label = Label(root, text=f"Score: {score}",
                   font=("Helvetica", 16), bg="#121212", fg="#03a9f4")
score_label.grid(row=4, column=1, pady=5)

# Chances label
chances_label = Label(root, text=f"Chances Left: {chances}",
                   font=("Helvetica", 16), bg="#121212", fg="#ff5722")
chances_label.grid(row=5, column=1, pady=5)

# Play again button (hidden initially)
play_again_btn = Button(root, text="🔄 Play Again", font=("Helvetica", 16, "bold"),
                        bg="#ff9800", fg="white", relief=FLAT, padx=10, pady=5,
                        command=restart_game)

root.mainloop()
