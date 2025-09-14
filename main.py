from tkinter import *
import pandas
import random

# ----------------------- CONSTANTS ----------------------------------#
BACKGROUND_COLOR = "#B1DDC6"
LEARNING_LANGUAGE = "Hindi"
TRANSLATION_LANGUAGE = "English"

# ----------------------- FILE PATHS ----------------------------------#
WORDS_TO_LEARN_FILE = "./data/words_to_learn.csv"
ORIGINAL_DATA_FILE = "./data/hindi_words.csv"

# ----------------------- DATA PROCESS ----------------------------------#
try:
    data = pandas.read_csv(WORDS_TO_LEARN_FILE)
except pandas.errors.EmptyDataError:
    data = pandas.read_csv(ORIGINAL_DATA_FILE)
except FileNotFoundError:
    data = pandas.read_csv(ORIGINAL_DATA_FILE)

data_dict = data.to_dict(orient="records")
current_card = {}

def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    try:
        current_card = random.choice(data_dict)
    except IndexError:
        canvas.itemconfig(title_text, text="Horray!!!", fill="black")
        canvas.itemconfig(word_text, text="Words list is Over", fill="black")
    else:
        canvas.itemconfig(title_text, text=LEARNING_LANGUAGE, fill="black")
        canvas.itemconfig(word_text, text=current_card[LEARNING_LANGUAGE], fill="black")

        flip_timer = window.after(3000, func=flip_card)
    finally:
        canvas.itemconfig(card_bg_image, image=card_front_img)

def flip_card():
    canvas.itemconfig(card_bg_image, image=card_back_img)
    canvas.itemconfig(title_text, text=TRANSLATION_LANGUAGE, fill="white")
    canvas.itemconfig(word_text, text=current_card[TRANSLATION_LANGUAGE], fill="white")

def known_word():
    try:
        data_dict.remove(current_card)
    except ValueError:
        pass
    else:
        df = pandas.DataFrame(data_dict)
        df.to_csv(WORDS_TO_LEARN_FILE, index=False)
    finally:
        next_card()

# ----------------------- UI SETUP ----------------------------------#
window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
flip_timer = window.after(3000, func=flip_card)

# Canvas
canvas = Canvas(height=526, width=800, bg=BACKGROUND_COLOR, highlightthickness=0)
card_front_img = PhotoImage(file="./images/card_front.png")
card_back_img = PhotoImage(file="./images/card_back.png")
card_bg_image = canvas.create_image(400, 263, image=card_front_img)
title_text = canvas.create_text(400,150, text="", font=("arial", 40, "italic"))
word_text = canvas.create_text(400,263, text="", font=("arial", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

# Button
wrong_btn_img = PhotoImage(file="./images/wrong.png")
wrong_btn = Button(image=wrong_btn_img, highlightthickness=0, bd = 0, command=next_card)
wrong_btn.grid(column=0, row=1, padx=20, pady=20)
right_btn_img = PhotoImage(file="./images/right.png")
right_btn = Button(image=right_btn_img, highlightthickness=0, bd=0, command=known_word)
right_btn.grid(column=1, row=1, padx=20, pady=20)

next_card()
window.mainloop()
