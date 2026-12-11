#   a123_apple_1.py
import random
import turtle as trtl
import random as rand

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

ground_height = -200
apple = trtl.Turtle()
apple.penup()

drawer = trtl.Turtle()
drawer.penup()
drawer.hideturtle()
drawer.goto(0, 100)

letter_list = ["A","B","C","D","E","F","G","H","I","J","K","L", "M","N","O",
               "P","Q","R","S","T","U", "V", "W", "X", "Y", "Z"]

current_letter = "A"

#-----functions-----
#TODO Create a function that takes a turtle as its parameter and gives that turtle (apple)
# a new location on the tree, only if the list of letters is not empty. Associate the
# turtle with a new letter selected at random from the list of letters
def reset_apple(active_apple):
    # Global variables
    global current_letter, letter_list
    # Check if there are letters in the list
    if(len(letter_list) != 0):
        # Move to a new random location
        active_apple.goto(rand.randint(-400, 400), rand.randint(200, 400))
        # Change the letter
        current_letter = random.choice(letter_list)
        # Draw the new apple and letter
        draw_apple(active_apple, current_letter)

# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple, current_letter):
  active_apple.shape(apple_image)
  active_apple.showturtle()
  draw_letter(current_letter)
  wn.update()

def drop_apple():
    # Watch the apple drop
    wn.tracer(True)
    # Drop to the ground
    apple.goto(apple.xcor(), ground_height)
    # Clear the letter
    drawer.clear()
    # Hide the turtle
    apple.hideturtle()
    # Don't show the apple reset
    wn.tracer(False)
    # Reset the apple
    reset_apple(apple)

def draw_letter(current_letter):
    drawer.color("white")
    drawer.write(current_letter, font=("Arial", 74, "bold"))

def type_A():
    if current_letter == "A":
        drop_apple()
def type_B():
    if current_letter == "B":
        drop_apple()

def type_C():
        if current_letter == "C":
            drop_apple()
def type_D():
    if current_letter == "D":
        drop_apple()

def type_E():
     if current_letter == "E":
        drop_apple()
def type_F():
    if current_letter == "F":
        drop_apple()
def type_G():
    if current_letter == "G":
        drop_apple()
def type_H():
    if current_letter == "H":
        drop_apple()
def type_I():
    if current_letter == "I":
        drop_apple()
def type_J():
    if current_letter == "J":
        drop_apple()
def type_K():
    if current_letter == "K":
        drop_apple()
def type_L():
    if current_letter == "L":
        drop_apple()
def type_M():
    if current_letter == "M":
        drop_apple()
def type_N():
    if current_letter == "N":
        drop_apple()
def type_O():
    if current_letter == "O":
        drop_apple()
def type_P():
    if current_letter == "P":
        drop_apple()
def type_Q():
    if current_letter == "Q":
        drop_apple()
def type_R():
    if current_letter == "R":
        drop_apple()
def type_S():
    if current_letter == "S":
        drop_apple()
def type_T():
    if current_letter == "T":
        drop_apple()
def type_U():
    if current_letter == "U":
        drop_apple()
def type_V():
    if current_letter == "V":
        drop_apple()
def type_W():
    if current_letter == "W":
        drop_apple()
def type_X():
    if current_letter == "X":
        drop_apple()
def type_Y():
    if current_letter == "Y":
        drop_apple()
def type_Z():
    if current_letter == "Z":
        drop_apple()

#-----function calls-----
draw_apple(apple, current_letter)

# Method for keybinding a
wn.onkeypress(type_A, "a")
wn.onkeypress(type_B, "b")
wn.onkeypress(type_C, "c")
wn.onkeypress(type_D, "d")
wn.onkeypress(type_E, "e")
wn.onkeypress(type_F, "f")
wn.onkeypress(type_G, "g")
wn.onkeypress(type_H, "h")
wn.onkeypress(type_I, "i")
wn.onkeypress(type_J, "j")
wn.onkeypress(type_K, "k")
wn.onkeypress(type_L, "l")
wn.onkeypress(type_M, "m")
wn.onkeypress(type_N, "n")
wn.onkeypress(type_O, "o")
wn.onkeypress(type_P, "p")
wn.onkeypress(type_Q, "q")
wn.onkeypress(type_R, "r")
wn.onkeypress(type_S, "s")
wn.onkeypress(type_T, "t")
wn.onkeypress(type_U, "u")
wn.onkeypress(type_V, "v")
wn.onkeypress(type_W, "w")
wn.onkeypress(type_X, "x")
wn.onkeypress(type_Y, "y")
wn.onkeypress(type_Z, "z")



# Watches for event to respond to
wn.listen()


wn.mainloop()