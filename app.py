import turtle as t

screen = t.Screen()
screen.bgcolor("blue")

pen = t.Turtle()
pen.color("white")

pen.shape("circle")

pen.forward(100)
pen.right(90)
pen.forward(100)
pen.right(90)
pen.forward(100)
pen.right(90)
pen.forward(100)

pen.penup()
pen.goto(-200, 165)
pen.pendown()

pen.begin_fill()
pen.forward(100)
pen.right(120)
pen.forward(100)
pen.right(120)
pen.forward(100)
pen.end_fill()

pen.penup()
pen.goto(200, 165)
pen.pendown()

pen.color("red")
pen.begin_fill()
pen.circle(60)
pen.end_fill()

pen.penup()
pen.goto(0, -200)
pen.pendown()

pen.color("cyan")
for i in range(30):
    pen.circle(5 * i)
    pen.circle(-5 * i)
    pen.right(i)

t.done()
