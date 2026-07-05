import time
from wake_display import wake_display

print("You have 120 seconds, turn your display off")
time.sleep(120)
print("calling wake display!")
wake_display()
print("Wake up, Did the screen wake up?")