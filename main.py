import turtle  # insertion for graphics
import tkinter as tk  # insertion for GUI elements
from tkinter import messagebox  # displays pop up
from PIL import Image, ImageTk  # insertion for images using the Tkinter library
import json  # JSON database is used to store the data
import os  # insertion for file handling (text files .txt)
import matplotlib as plt  # insertion for graphs (bar charts, line graphs)

screen = turtle.Screen()
screen.setup(width=1376, height=768)  # picture resolution in pixels

def display_home():
    screen.bgpic("home.gif")

    def click(x, y):  # click function to make the screen clickable
        print(x, y)  # x and y coordinates of the mouse click

        if x >= -375 and x <= -223 and y >= 220 and y <= 348:  # About Us Label
            open_aboutus = turtle.textinput(
                "About Us",
                "Welcome to the About Us page!"
            )

        if x >= -204 and x <= -55 and y >= 217 and y <= 344:  # Fashion Label
            open_fashion = turtle.textinput(
                "Fashion",
                "Welcome to the Fashion page!"
            )

        if x >= -634 and x <= -323 and y >= -230 and y <= -8:  # Cloth and Styling (Home screen)
            open_clth = turtle.textinput(
                "Cloth and Styling",
                "Welcome to the Cloth and Styling page!"
            )

    turtle.onscreenclick(click)

turtle.listen()
turtle.done()

display_home()
screen.mainloop()