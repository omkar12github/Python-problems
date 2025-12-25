import turtle

# Set up the turtle screen
screen = turtle.Screen()
screen.bgcolor("black")  # Background color
screen.title("Happy Engineers Day 2K24")

# Set up the turtle
pen = turtle.Turtle()
pen.speed(3)  # Speed of the turtle
colors = ["red", "yellow", "green", "blue", "orange", "purple", "white", "cyan"]

# Function to write colorful text
def write_text(text, font_size, x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    for i, letter in enumerate(text):
        pen.color(colors[i % len(colors)])
        pen.write(letter, align="center", font=("Arial", font_size, "bold"))
        pen.forward(30)

# Write "HAPPY ENGINEERS DAY 2K24" on the screen
pen.hideturtle()
write_text("HAPPY ENGINEERS DAY", 36, -240, 50)
write_text("2K24", 36, -50, -50)

# End the drawing
turtle.done()
