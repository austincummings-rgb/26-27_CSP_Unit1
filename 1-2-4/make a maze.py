import turtle as trtl

painter = trtl.Turtle()

painter.pensize(4)

path_width = 15
wall_length = path_width

for x in range(25):
     if x < 8:
    painter.left(90)
    painter.forward(wall_length)
    wall_length += path_width
    elif x > 4:
     painter.left(90)
    painter.forward(10)
    painter.penup()
    painter.forward(path_width*2)
    painter.pendown()
    painter.forward(wall_length) - 10
    wall_length = path_width


painter.hideturtle()
wn = trtl.Screen()
wn.mainloop()
