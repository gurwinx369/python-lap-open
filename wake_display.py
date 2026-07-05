import ctypes
import platform
import tkinter as tk

SYSTEM = platform.system()


def _fade_overlay(duration=1.5, steps=30):
    """Creates a fullscreen black window and fades it to transparent."""
    root = tk.Tk()
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    root.configure(bg="black")
    root.overrideredirect(True)  # no title bar/borders

    # Start fully opaque black
    root.attributes("-alpha", 1.0)

    step_delay = int((duration * 1000) / steps)

    def fade(step=0):
        if step >= steps:
            root.destroy()
            return
        alpha = 1.0 - (step / steps)
        root.attributes("-alpha", alpha)
        root.after(step_delay, fade, step + 1)

    root.after(50, fade)  # tiny delay before starting fade
    root.mainloop()


def wake_display():
    try:
        if SYSTEM == "Windows":
            ES_CONTINUOUS = 0x80000000
            ES_DISPLAY_REQUIRED = 0x00000002
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_DISPLAY_REQUIRED
            )
            ctypes.windll.user32.keybd_event(0x10, 0, 0, 0)  # Shift down
            ctypes.windll.user32.keybd_event(0x10, 0, 2, 0)  # Shift up

            # Give the display a moment to physically wake before drawing overlay
            ctypes.windll.kernel32.Sleep(300)  # milliseconds
            _fade_overlay(duration=1.5, steps=30)

        else:
            print(f"Unsupported OS: {SYSTEM}")
    except Exception as err:
        print(f"Failed to wake up the display: {err}")