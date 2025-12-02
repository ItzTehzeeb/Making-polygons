import turtle

turtle.Screen().bgcolor("lavender")

sc = turtle.Screen()
sc.setup(500, 300)

turtle.title("A hexagon!")

#Triangle


board = turtle.Turtle()
for i in range(6):
    board.forward(50)
    board.left(60)
    board.forward(50)

turtle.done()
