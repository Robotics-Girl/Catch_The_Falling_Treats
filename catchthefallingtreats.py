import tkinter as tk 
import random 
window = tk.Tk()
window.geometry("400x600")
window.title("Catch The Falling Treats!")
canvas = tk.Canvas(window, width=400, height=600, bg="lightblue" )
canvas.pack()
player = canvas.create_text(200, 500, text = "😋", font = ("Arial", 70))
treat_emoji = "🍪"
treats_id=[]
speed = 10
random_number = random.randint(-2,2)
def spawn_treat():
    random_x_value_spawn = random.randint(0,400)
    new_id = canvas.create_text(random_x_value_spawn, 50, text = treat_emoji, font = ("Arial", 10))
    treats_id.append(new_id)
def move_treat():
    for treat_id in treats_id: 
        canvas.move(treat_id, random_number, speed)
    canvas.after(10, move_treat)
      #it's going out of bounds, which i don't want - maybe something like if the random_x_value is out of bounds (if statement) - go the opposite of its speed - maybe if it's a positive number multiple it by a - to make it a negative to change the speed 
      
spawn_treat()
move_treat()
window.mainloop()