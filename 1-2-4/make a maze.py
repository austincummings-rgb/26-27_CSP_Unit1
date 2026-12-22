import turtle as trtl
import random as rand

# Setup Turtles
maze_drawer = trtl.Turtle()
maze_drawer.left(90)
maze_drawer.pensize(5)
maze_drawer.speed(0)


maze_runner = trtl.Turtle()
maze_runner.penup()
maze_runner.goto(-40, -40)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

# Functions
def draw_door():
    maze_drawer.penup()
    maze_drawer.forward(increment * 2)
    maze_drawer.pendown()


def up():
    maze_runner.setheading(90)
    maze_runner.forward(2)
def down():
    maze_runner.setheading(270)
    maze_runner.forward(2)
def left():
    maze_runner.setheading(180)
    maze_runner.forward(2)
def right():
    maze_runner.setheading(0)
    maze_runner.forward(2)

def draw_barrier():
    maze_drawer.left(90)
    maze_drawer.forward(increment * 2)
    maze_drawer.backward(increment * 2)
    maze_drawer.right(90)

for steps in range(num_walls):
    # increment wall-length
    wall_length += increment

    if steps > 4:
        # Randomize start of the door
        door_start = rand.randint(increment * 2,(wall_length - increment * 2))
        barrier_start = rand.randint(increment * 2, (wall_length - increment * 2))

        # Keep regenerating until they are not equal
        # while (door_start == barrier_start)
        while(abs(door_start - barrier_start) < (increment * 2)):
            door_start = rand.randint(increment * 2, (wall_length - increment * 2))
            barrier_start = rand.randint(increment * 2, (wall_length - increment * 2))

        # If the door is first
        if door_start < barrier_start:
            # draw to the start of door
            maze_drawer.forward(door_start)

            # Draw the door
            draw_door()

            # Barrier Start Past the door
            maze_drawer.forward(barrier_start - door_start - (increment *2))

            # Draw the Barrier
            draw_barrier()

            # Draw the rest of the wall
            maze_drawer.forward(wall_length - barrier_start)

        # Barrier comes first
        else:
            # Draw to the start of the barrier
            maze_drawer.forward(barrier_start)

            # Draw the barrier
            draw_barrier()

            # Draw to door start
            maze_drawer.forward(door_start - barrier_start)

            # Draw the door
            draw_door()

            # Draw rest of the wall
            maze_drawer.forward(wall_length - door_start - increment * 2)

    else:
        maze_drawer.forward(wall_length)

    # Turn maze_drawer left for next wall
    maze_drawer.left(90)

maze_drawer.hideturtle()

wn = trtl.Screen()
wn.onkeypress(up, "w")
wn.onkeypress(left, "a")
wn.onkeypress(down, "s")
wn.onkeypress(right, "d")

wn.listen()

wn.mainloop()
