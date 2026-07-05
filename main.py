import time
from clap_detector_script import detect_double_clap
from wake_display import wake_display

def main():
    while True:
        if detect_double_clap():
            print("Double clap detected!")
            wake_display()

        time.sleep(1/60)
            


if __name__ == "__main__":
    main()
