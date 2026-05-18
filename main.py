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

    # ── Coordinate reference ─────────────────────────────────────────────────
    # Screen : 1376 × 768 px, origin at centre
    # Formula: x_turtle = pixel_x − 688
    #          y_turtle = 384 − pixel_y   (y positive = upward)
    #
    # ┌─────────────────────────────────────────────────────────────────────┐
    # │  LEARN CARDS  (pixel rows 455 → 668, turtle y −71 → −284)          │
    # │                                                                     │
    # │  pixel_x range   turtle_x range   card                             │
    # │  12  → 338       −676 → −350      Card 1 · Traditional Dances      │
    # │  350 → 676       −338 →  −12      Card 2 · Prepare Ndolé           │
    # │  688 → 1014       0   →  326      Card 3 · Style Toghu & Fashion   │
    # │  1026 → 1364     338  →  676      Card 4 · Play Bikutsi Rhythms    │
    # └─────────────────────────────────────────────────────────────────────┘

    # Vertical band shared by all four learn cards
    CARD_Y_TOP    = -71    # turtle y ≈ pixel row 455 (top of card images)
    CARD_Y_BOTTOM = -284   # turtle y ≈ pixel row 668 (bottom of START LEARNING btn)

    # Each card defined by its horizontal turtle-x bounds and course name
    CARDS = [
        # Card 1 – leftmost
        {
            "name": "Traditional Dances",
            "subtitle": "Master Bamum moves · Bikutsi & Makossa",
            "x1": -676, "x2": -350,
        },
        # Card 2
        {
            "name": "Prepare Ndolé",
            "subtitle": "Authentic Cameroon Recipe · Step-by-step cooking",
            "x1": -338, "x2": -12,
        },
        # Card 3
        {
            "name": "Style Toghu & Fashion",
            "subtitle": "Modern Cameroonian Styles · Ankara designs",
            "x1": 0, "x2": 326,
        },
        # Card 4 – rightmost
        {
            "name": "Play Bikutsi Rhythms",
            "subtitle": "Traditional Drumming & Beats · Master the rhythm",
            "x1": 338, "x2": 676,
        },
    ]

    def click(x, y):
        print(f"click → turtle ({x:.0f}, {y:.0f})")

        # ── Learn cards (entire card area is clickable) ───────────────────────
        if CARD_Y_BOTTOM <= y <= CARD_Y_TOP:
            for card in CARDS:
                if card["x1"] <= x <= card["x2"]:
                    print(f"  → opening signup for: {card['name']}")
                    signup(card["name"])
                    return

    turtle.onscreenclick(click)

display_home()
turtle.listen()
screen.mainloop()
