import turtle

turtle.Screen().bgcolor("gray")

sc = turtle.Screen()
sc.setup(500, 300)

turtle.title("A rectangle!")

#Triangle

board = turtle.Turtle()
for i in range(2):
    board.forward(100)
    board.left(90)
    board.forward(50)
    board.left(90)

turtle.done()
