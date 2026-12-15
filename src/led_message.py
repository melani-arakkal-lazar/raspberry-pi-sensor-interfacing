"""Display a scrolling message on the Sense HAT LED matrix."""
from sense_hat import SenseHat

sense = SenseHat()
sense.show_message("Hello, Embedded AI!", text_colour=[255, 0, 0])
