import tkinter as tk
import random

score = 0

fenetre = tk.Tk()
fenetre.title("Attrape le carré")

canvas = tk.Canvas(fenetre, width=400, height=400, bg="white")
canvas.pack()

label = tk.Label(fenetre, text="Score : 0")
label.pack()

carre = canvas.create_rectangle(0, 0, 40, 40, fill="red")

def deplacer():
    x = random.randint(0, 360)
    y = random.randint(0, 360)
    canvas.coords(carre, x, y, x + 40, y + 40)

def clic(event):
    global score
    touches = canvas.find_overlapping(event.x, event.y, event.x, event.y)
    if carre in touches:
        score += 1
        label.config(text=f"Score : {score}")
        deplacer()

canvas.bind("<Button-1>", clic)
deplacer()
fenetre.mainloop()