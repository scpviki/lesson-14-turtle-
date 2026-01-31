import turtle
turtle.Screen().bgcolor("red")
star=turtle.Turtle()
#first triangle 
star.forward(200)
star.left(120)
star.forward(200)
star.left(120)
star.forward(200)


#going to location of second triange
star.penup()
star.right(150)
star.forward(100)
star.pendown()


#2nd triangle
star.right(90)
star.forward(200)
star.right(120)
star.forward(200)
star.right(120)
star.forward(200)


turtle.done()