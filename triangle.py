import turtle

turtle.Screen().bgcolor("orange")

sc = turtle.Screen()
sc.setup(500, 300)

turtle.title("A triangle!")

#Triangle

board = turtle.Turtle()
for i in range(3):
    board.left(60)
    board.forward(100)
    board.left(60)

turtle.done()
