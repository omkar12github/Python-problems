import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Engineers Day 2K24")

# Set up the turtle
pen = turtle.Turtle()
pen.speed(5)

# Function to display colorful text
def display_colorful_text(text, x, y, font=("Arial", 36, "bold"), colors=None):
    if colors is None:
        colors = ["red", "yellow", "blue", "green", "cyan", "magenta", "orange"]
    
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    
    for index, char in enumerate(text):
        pen.color(colors[index % len(colors)])
        pen.write(char, move=False, align="center", font=font)
        pen.penup()
        pen.forward(30)  # Move the pen right for next character
        pen.pendown()

# Display "HAPPY ENGINEERS DAY 2K24" in colorful style
display_colorful_text("HAPPY ENGINEERS DAY 2K24", -400, 100, ("Arial", 36, "bold"))

# Move the pen down to leave 5+ rows of space
pen.penup()
pen.goto(0, -50)
pen.pendown()

# Function to display your name in cursive and colorful
def display_name_in_cursive(text, x, y, font=("Courier", 36, "italic"), colors=None):
    if colors is None:
        colors = ["purple", "cyan", "light green", "orange", "pink"]
    
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    
    for index, char in enumerate(text):
        pen.color(colors[index % len(colors)])
        pen.write(char, move=False, align="center", font=font)
        pen.penup()
        pen.forward(25)  # Move the pen right for next character
        pen.pendown()

# Display the name "Om Pandit" at the bottom right corner in cursive
display_name_in_cursive("Om Pandit", 150, -250, ("Courier", 36, "italic"))

# Hide the turtle and keep the window open
pen.hideturtle()
turtle.done()
