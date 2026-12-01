import turtle

# Set up the screen and pen
screen = turtle.Screen()
screen.bgcolor("white")

pen = turtle.Turtle()
pen.color("red", "pink")  # Border color: red, Fill color: pink
pen.pensize(3)
pen.speed(3)

# Function to draw the rounded top curves
def draw_curve():
    for _ in range(200):
        pen.right(1)
        pen.forward(1)

# Draw and fill the heart
pen.begin_fill()
pen.left(140)
pen.forward(113)
draw_curve()
pen.left(120)
draw_curve()
pen.forward(112)
pen.end_fill()

# Hide the cursor and keep the window open
pen.hideturtle()
turtle.done()