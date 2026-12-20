# -- coding: utf-8 --
"""
Created on Sun Dec  7 10:09:37 2025

@author: Saikumar.Gudavadla
"""
import sys
print(sys.executable)
import tkinter as tk
#import serial
import time

# ----------------------------------------------------
# Change this to your Arduino COM port:
# Windows example: "COM3"s
# Mac/Linux: "/dev/ttyUSB0"
# ----------------------------------------------------
PORT = "COM3"
BAUD = 9600

# connect to Arduino
ser = serial.Serial(PORT, BAUD)
time.sleep(2)  # wait for Arduino to reboot

# GUI setup
root = tk.Tk()
root.title("Arduino LED Visualizer")

CANVAS_WIDTH = 400
CANVAS_HEIGHT = 250

canvas = tk.Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="black")
canvas.pack()

# Bar width and spacing
bar_width = 80

# Create bars (height starts at zero)
red_bar = canvas.create_rectangle(40, CANVAS_HEIGHT, 40 + bar_width, CANVAS_HEIGHT, fill="red")
green_bar = canvas.create_rectangle(160, CANVAS_HEIGHT, 160 + bar_width, CANVAS_HEIGHT, fill="green")
blue_bar = canvas.create_rectangle(280, CANVAS_HEIGHT, 280 + bar_width, CANVAS_HEIGHT, fill="blue")

label = tk.Label(root, text="Waiting for Arduino...", fg="white", bg="black")
label.pack(pady=5)


def update_gui():
    """
    Reads a line from Arduino in the format: 1,0,1
    And updates the GUI bar heights.
    """
    try:
        line = ser.readline().decode().strip()
        parts = line.split(",")

        # ONLY ENTER HERE IF 3 VALUES RECEIVED
        if len(parts) == 3:
            r = int(parts[0])
            g = int(parts[1])
            b = int(parts[2])

            label.config(text=f"LED States → R:{r}, G:{g},B:{b}")

            # Convert LED ON/OFF to bar heights
            def bar_height(val):
                return CANVAS_HEIGHT - (val * 200)

            canvas.coords(red_bar, 40, bar_height(r), 40 + bar_width, CANVAS_HEIGHT)
            canvas.coords(green_bar, 160, bar_height(g), 160 + bar_width, CANVAS_HEIGHT)
            canvas.coords(blue_bar, 280, bar_height(b), 280 + bar_width, CANVAS_HEIGHT)

    except Exception as e:
        print("Read error:", e)

    root.after(50, update_gui)


# Start updating GUI
update_gui()

# Start GUI loop
root.mainloop()