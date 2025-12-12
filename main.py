import random
import turtle
from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=500, height=400)

is_race_on = False

user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win? Pick your color: ")
colors = ["red", "blue", "green", "black", "purple", "yellow"]
y_coordinate = [-100, -60, -20, 20, 60, 100]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[turtle_index])
    new_turtle.goto(x=-230, y=y_coordinate[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            win_color = turtle.pencolor()
            if win_color == user_bet:
                print("Your Turtle won!")
            else:
                print(f"Your turtle lost. The {win_color} turtle won")
        distance = random.randint(0, 10)
        turtle.forward(distance)

screen.exitonclick()