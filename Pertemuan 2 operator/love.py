import turtle

# Atur layar
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Love dengan Python")

# Buat turtle
pen = turtle.Turtle()
pen.color("red")
pen.fillcolor("red")
pen.speed(3)

# Gambar love
pen.begin_fill()
pen.left(50)
pen.forward(133)
pen.circle(50, 200)
pen.right(140)
pen.circle(50, 200)
pen.forward(133)
pen.end_fill()

pen.hideturtle()

# Biar window tidak langsung close
screen.mainloop()
