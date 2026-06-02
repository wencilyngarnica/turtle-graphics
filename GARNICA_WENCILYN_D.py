import turtle

# Set up the turtle screen
screen = turtle.Screen()
screen.bgcolor("skyblue")

# Create the turtle object
t = turtle.Turtle()


# Define the colors
colors = ["red", "orange", "yellow", "green", "cyan", "brown"]

# Write the string "name" 
text = "WENCILYN DISO-ACIDO GARNICA"
x = -550
y = 100

for char in text:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(colors[ord(char) % len(colors)])
    t.write(char, font=("old english text MT", 30, "bold"))
    x += 40

# Hide the turtle object
t.hideturtle()

# Exit on click
turtle.exitonclick()