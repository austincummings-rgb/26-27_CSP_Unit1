
import turtle as trtl
from sys import argv

wn = trtl.Screen()
drawer = trtl.Turtle()
wn.setup(width=1.0, height=1.0)

#function
def draw_c():
  drawer.write("c", font=("Arial", 74, "bold"))

#Event Call
#Method for keybinding c
wn.onkeypress(draw_c, "c")


#watches for event to respond to
wn.listen()

wn.mainloop()