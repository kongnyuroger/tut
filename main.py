import turtle  # insertion for graphics
import tkinter as tk  # insertion for GUI elements
from tkinter import messagebox  # displays pop up
from PIL import Image, ImageTk  # insertion for images using the Tkinter library
import json  # JSON database is used to store the data
import os  # insertion for file handling (text files .txt)
import matplotlib as plt  # insertion for graphs (bar charts, line graphs)

screen = turtle.Screen()
screen.setup(width=1376, height=768)  # picture resolution in pixels

# ── Sign-up popup ────────────────────────────────────────────────────────────
def signup(course_name):
    root = tk.Toplevel(screen.getcanvas().winfo_toplevel())
    root.title(f"Sign Up – {course_name}")
    root.geometry("420x340")
    root.resizable(False, False)
    root.configure(bg="#1a1a2e")
    root.grab_set()  # make it modal

    # Header
    tk.Label(root, text="Sign Up to Start Learning",
             font=("Arial", 13), bg="#1a1a2e", fg="#ffffff").pack(pady=(20, 4))
    tk.Label(root, text=course_name,
             font=("Arial", 17, "bold"), bg="#1a1a2e", fg="#ffd700").pack(pady=(0, 18))

    # Name field
    tk.Label(root, text="Full Name", font=("Arial", 11),
             bg="#1a1a2e", fg="#cccccc", anchor="w").pack(padx=40, fill="x")
    name_entry = tk.Entry(root, font=("Arial", 11), width=36,
                          bg="#2a2a4a", fg="white", insertbackground="white",
                          relief="flat", bd=4)
    name_entry.pack(padx=40, pady=(2, 10))

    # Email field
    tk.Label(root, text="Email Address", font=("Arial", 11),
             bg="#1a1a2e", fg="#cccccc", anchor="w").pack(padx=40, fill="x")
    email_entry = tk.Entry(root, font=("Arial", 11), width=36,
                           bg="#2a2a4a", fg="white", insertbackground="white",
                           relief="flat", bd=4)
    email_entry.pack(padx=40, pady=(2, 18))

    # Submit
    def submit():
        name  = name_entry.get().strip()
        email = email_entry.get().strip()
        if name and email:
            messagebox.showinfo(
                "You're In!",
                f"Welcome, {name}!\nYou have signed up for:\n{course_name}",
                parent=root
            )
            root.destroy()
        else:
            messagebox.showwarning("Missing Info",
                                   "Please fill in both fields.", parent=root)

    tk.Button(root, text="Sign Up →", command=submit,
              font=("Arial", 12, "bold"), bg="#ffd700", fg="#1a1a2e",
              activebackground="#e6c200", relief="flat",
              padx=24, pady=8, cursor="hand2").pack()

# ── Home screen ──────────────────────────────────────────────────────────────
def display_home():
    screen.bgpic("home.gif")

    # Turtle coordinate system: origin at centre of 1376×768 window
    #   x  →  pixel_x − 688   (range −688 … +688)
    #   y  →  384 − pixel_y   (range +384 … −384, y positive upward)
    #
    # Learn-card section sits between pixel rows ~460–665 (turtle y −76 … −281)
    # Four cards split the width in roughly equal quarters.
    #
    # Card              pixel x        turtle x
    # ─────────────────────────────────────────
    # Traditional Dances   12–336      −676…−352
    # Prepare Ndolé       348–672      −340…−16
    # Style Toghu&Fashion  684–1008      −4… 320
    # Play Bikutsi Rhythms 1020–1364     332… 676

    CARD_Y_TOP    = -76    # turtle y of card top edge
    CARD_Y_BOTTOM = -281   # turtle y of card bottom edge

    CARDS = [
        {"name": "Traditional Dances",    "x1": -676, "x2": -352},
        {"name": "Prepare Ndolé",         "x1": -340, "x2":  -16},
        {"name": "Style Toghu & Fashion", "x1":   -4, "x2":  320},
        {"name": "Play Bikutsi Rhythms",  "x1":  332, "x2":  676},
    ]

    def click(x, y):
        print(f"click → turtle ({x:.0f}, {y:.0f})")

        # ── Learn cards ──────────────────────────────────────────────────────
        if CARD_Y_BOTTOM <= y <= CARD_Y_TOP:
            for card in CARDS:
                if card["x1"] <= x <= card["x2"]:
                    signup(card["name"])
                    return

        # ── Nav bar (existing labels) ─────────────────────────────────────────
        if x >= -375 and x <= -223 and y >= 220 and y <= 348:   # About Us
            turtle.textinput("About Us", "Welcome to the About Us page!")

        if x >= -204 and x <= -55 and y >= 217 and y <= 344:    # Fashion
            turtle.textinput("Fashion", "Welcome to the Fashion page!")

        if x >= -634 and x <= -323 and y >= -230 and y <= -8:   # Cloth & Styling
            turtle.textinput("Cloth and Styling", "Welcome to the Cloth and Styling page!")

    turtle.onscreenclick(click)

display_home()
turtle.listen()
screen.mainloop()
