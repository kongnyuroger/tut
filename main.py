import pprint
import turtle  # insertion for graphics
import tkinter as tk  # insertion for GUI elements
from tkinter import messagebox  # displays pop up
from PIL import Image, ImageTk  # insertion for images using the Tkinter library
import json  # JSON database is used to store the data
import os  # insertion for file handling (text files .txt)
import matplotlib as plt  # insertion for graphs (bar charts, line graphs)
import threading
from PIL import ImageSequence


screen = turtle.Screen()
screen.setup(width=1376, height=768)  # picture resolution in pixels

get_username = ""
get_password = ""

get_username1 = ""
get_password1 = ""

IMAGE_CACHE = {}


def load_Image_assets():
    gif_image = Image.open("user_login.gif")
    IMAGE_CACHE["login.gif"] = [
        ImageTk.PhotoImage(
            frame.copy().convert("RGBA").resize((1376, 768)),
        )
        for frame in ImageSequence.Iterator(gif_image)
    ]


def displaying_home():
    root = screen.getcanvas().winfo_toplevel()  # parent screen
    screen4 = tk.Toplevel(root)  # child screen
    screen4.title("Home")
    screen4.geometry("1376x768")
    screen4.resizable(False, False)  # user cannot resize the screen
    screen4.config(bg="black")
    # Bug fix: removed screen4.mainloop() — Toplevels share the root event loop


def login_screen():
    root = screen.getcanvas().winfo_toplevel()  # parent screen
    screen3 = tk.Toplevel(root)  # child screen
    screen3.title("Login")
    screen3.geometry("1376x768")
    screen3.resizable(False, False)
    # display login waiting screen (static image shown while GIF loads)
    mboa_image = ImageTk.PhotoImage(
        Image.open("option1.png").resize((1376, 768)), master=screen3
    )

    label = tk.Label(screen3, image=mboa_image, bg="black")
    label.image = mboa_image
    label.pack()
    username_textbox2 = tk.Entry(
        screen3, font=("Arial", 15), bg="#ffffff", fg="#2e1e0f", bd=0
    )

    password_textbox2 = tk.Entry(
        screen3, font=("Arial", 15), bg="#ffffff", fg="#2e1e0f", bd=0, show="*"
    )

    def authenticate_login():
        global get_username1, get_password1
        get_username1 = username_textbox2.get()
        get_password1 = password_textbox2.get()
        print(get_username1, get_password1)  # Bug fix: was printing get_password (wrong variable)
        try:
            with open("users.json", "r") as file:
                users = json.load(file)
                if get_username1 in users and users[get_username1] == get_password1:
                    messagebox.showinfo("Success", "Login Successful")
                    screen3.destroy()
                    displaying_home()
                else:
                    messagebox.showerror("Error", "Invalid username or password")
                    username_textbox2.delete(0, tk.END)
                    password_textbox2.delete(0, tk.END)
        except FileNotFoundError:
            messagebox.showerror("Error", "Database file not found")

    login_button2 = tk.Button(
        screen3,
        text="Login",
        command=authenticate_login,
        font=("Helvetica", 20, "bold"),
        bg="#e4cea7",
        fg="#2e1e0f",
        relief="flat",
        bd=0,
    )

    # Bug fix: was calling login_screen() again (recursive loop).
    # Now closes login and opens signup.
    def go_to_signup():
        screen3.destroy()
        display_signup()

    signup_button2 = tk.Button(
        screen3,
        text="Signup",
        command=go_to_signup,
        font=("Helvetica", 10),
        bg="#e4cea7",
        fg="#2e1e0f",
        relief="flat",
        bd=0,
        cursor="hand2",
    )

    def animate(frames, frame_index=0):
        frame_index = frame_index % len(frames)
        try:
            label.config(image=frames[frame_index])
            screen3.after(30, animate, frames, frame_index + 1)
        except tk.TclError:  # window was closed — stop silently
            pass

    def load_and_play():
        image = Image.open("user_login.gif")
        raw_frames = [
            frame.copy().convert("RGBA").resize((1376, 768))
            for frame in ImageSequence.Iterator(image)
        ]

        def start_animation():
            try:
                frames = [ImageTk.PhotoImage(frame, master=screen3) for frame in raw_frames]
                # Bug fix: store frames on the widget so they are not garbage-collected
                screen3._frames = frames
                username_textbox2.place(x=563, y=347, width=245, height=30)
                password_textbox2.place(x=563, y=415, width=245, height=30)
                login_button2.place(x=580, y=490, width=190, height=40)
                signup_button2.place(x=744, y=537, width=110, height=28)
                animate(frames)
            except tk.TclError:  # window closed before thread finished loading
                pass

        screen3.after(0, start_animation)

    threading.Thread(
        target=load_and_play, daemon=True
    ).start()


def display_home():
    screen.bgpic("home.gif")

    def click(x, y):  # click function to make the screen clickable
        print(x, y)  # x and y coordinates of the mouse click
        CARD_Y_TOP = -71  # turtle y ≈ pixel row 455 (top of card images)
        CARD_Y_BOTTOM = -284  # turtle y ≈ pixel row 668 (bottom of START LEARNING btn)
        if (
            x >= -676 and x <= -350 and y >= CARD_Y_BOTTOM and y <= CARD_Y_TOP
        ):  # About Us Label
            display_signup()

        if (
            x >= -338 and x <= -12 and y >= CARD_Y_BOTTOM and y <= CARD_Y_TOP
        ):  # Fashion Label
            display_signup()

        if (
            x >= 0 and x <= 326 and y >= CARD_Y_BOTTOM and y <= CARD_Y_TOP
        ):  # Fashion Label
            display_signup()
        if (
            x >= 338 and x <= 676 and y >= CARD_Y_BOTTOM and y <= CARD_Y_TOP
        ):  # Fashion Label
            display_signup()

    turtle.onscreenclick(click)


# ── Sign-up popup ────────────────────────────────────────────────────────────
def display_signup():
    root = screen.getcanvas().winfo_toplevel()  # parent screen
    screen2 = tk.Toplevel(root)  # child screen
    screen2.title("Sign Up")
    screen2.geometry("1376x768")
    screen2.resizable(False, False)  # user cannot resize the screen

    image1 = Image.open("mbf4.png").resize((1376, 768))
    background_ImageLabel = ImageTk.PhotoImage(image1, master=screen2)

    label1 = tk.Label(screen2, image=background_ImageLabel)
    label1.image = background_ImageLabel  # Bug fix: keep reference to prevent GC
    label1.pack()

    username_textbox = tk.Entry(
        screen2, font=("Arial", 15), bg="#e4cea7", fg="#2e1e0f", bd=0
    )
    username_textbox.place(x=563, y=347, width=245, height=30)

    password_textbox = tk.Entry(
        screen2, font=("Arial", 15), bg="#e4cea7", fg="#2e1e0f", bd=0, show="*"
    )
    password_textbox.place(x=563, y=415, width=245, height=30)

    def authenticate_signup():
        global get_username, get_password
        get_username = username_textbox.get()
        get_password = password_textbox.get()
        Database_file = "users.json"

        def load_database():
            if not os.path.exists(Database_file):
                return {}
            with open(Database_file, "r") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return {}

        def save_data(data):
            with open(Database_file, "w") as file:
                json.dump(data, file, indent=4)

        def user_SignUp():
            global get_username, get_password
            # Bug fix: Entry.get() returns "" not None — must check for empty string
            if not get_username or not get_password:
                messagebox.showerror("Error", "Please enter a username and password")
                return

            users = load_database()

            if get_username in users:
                messagebox.showerror("Error", "Username already exists")
                return  # Bug fix: added return so we don't fall through to save

            # Bug fix: removed `if get_password in users` — that checked the password
            # against dictionary keys (usernames), which is always wrong

            users[get_username] = get_password
            save_data(users)
            messagebox.showinfo("Success", "Sign Up Successful")
            screen2.destroy()

        user_SignUp()

    signup_button = tk.Button(
        screen2,
        text="Sign Up",
        command=authenticate_signup,
        font=("Helvetica", 20, "bold"),
        bg="#e4cea7",
        fg="#2e1e0f",
        relief="flat",
        bd=0,
    )
    signup_button.place(x=563, y=490, width=245, height=40)

    # Bug fix: was calling login_screen() while leaving signup open.
    # Now closes signup first, then opens login (clean single-window flow).
    def go_to_login():
        screen2.destroy()
        login_screen()

    login_button = tk.Button(
        screen2,
        text="Login",
        command=go_to_login,
        font=("Helvetica", 10),
        bg="#e4cea7",
        fg="#2e1e0f",
        relief="flat",
        bd=0,
        cursor="hand2",
    )
    login_button.place(x=730, y=537, width=110, height=28)
    # Bug fix: removed screen2.mainloop() — nested event loops break Toplevel behaviour


display_home()
turtle.listen()
screen.mainloop()
