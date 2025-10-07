from turtle import Turtle, Screen

tim = Turtle()
tim.shape("turtle")
screen = Screen()


def move_forwards():
    tim.forward(10)


def clockwise():
    tim.right(5)


def anti_clockwise():
    tim.left(5)

def backwards():
    tim.backward(10)


def clear_screen():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()


screen.listen()
screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=backwards)
screen.onkey(key="d", fun=clockwise)
screen.onkey(key="a", fun=anti_clockwise)
screen.onkey(key="c", fun=clear_screen)

screen.exitonclick()