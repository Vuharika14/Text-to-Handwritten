import tkinter as tk
from tkinter import filedialog, colorchooser
from PIL import Image, ImageDraw, ImageFont
import os

# ---------------- CHECK FOLDERS ----------------
if not os.path.exists("output"):
    os.makedirs("output")

if not os.path.exists("fonts"):
    os.makedirs("fonts")


# ---------------- AUTO FILE NAME ----------------
def get_next_filename():
    files = os.listdir("output")
    count = 1

    while True:
        name = f"handwriting_{count}.png"
        if name not in files:
            return f"output/{name}"
        count += 1


# ---------------- GENERATE HANDWRITING ----------------
def generate_handwriting():
    text = input_box.get("1.0", tk.END).strip()

    if not text:
        status_label.config(text="❌ Please enter some text!", fg="red")
        return

    font_name = font_var.get()
    font_path = f"fonts/{font_name}"

    if not os.path.exists(font_path):
        status_label.config(text=f"❌ Font not found: {font_name}", fg="red")
        return

    try:
        font = ImageFont.truetype(font_path, font_size_var.get())
    except:
        status_label.config(text="❌ Unable to load font. Use a valid TTF file.", fg="red")
        return

    image_width = 1800
    margin = 100
    max_width = image_width - 2 * margin

    line_height = 50
    y = margin

    # Create blank white page
    image = Image.new("RGB", (image_width, 2500), "white")
    draw = ImageDraw.Draw(image)

    words = text.split()
    line = ""

    for word in words:
        test_line = line + word + " "
        if draw.textlength(test_line, font=font) <= max_width:
            line = test_line
        else:
            draw.text((margin, y), line, font=font, fill=pen_color)
            y += line_height
            line = word + " "

    draw.text((margin, y), line, font=font, fill=pen_color)

    # 🔥 AUTO-GENERATED UNIQUE FILE NAME
    output_path = get_next_filename()
    image.save(output_path)

    status_label.config(text=f"✅ Saved as: {output_path}", fg="green")


# ---------------- COLOR PICKER ----------------
def choose_color():
    global pen_color
    color = colorchooser.askcolor(title="Choose Pen Color")
    if color[1]:
        pen_color = color[1]
        color_btn.config(bg=pen_color)


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Text-to-Handwriting Converter")
root.geometry("750x700")
root.configure(bg="#f0f0f0")

title_label = tk.Label(root, text="📝 Text-to-Handwriting Converter",
                       font=("Arial", 22, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

# Text Entry Box
input_box = tk.Text(root, height=15, width=75, font=("Arial", 12))
input_box.pack(pady=10)

# Font selection
font_var = tk.StringVar()
font_var.set("hand.ttf")

font_label = tk.Label(root, text="Select Handwriting Font:",
                      font=("Arial", 12), bg="#f0f0f0")
font_label.pack()

font_menu = tk.OptionMenu(root, font_var, "handwriting.ttf", "hand.ttf")
font_menu.pack(pady=5)

# Font size
font_size_var = tk.IntVar()
font_size_var.set(30)

size_label = tk.Label(root, text="Font Size:", font=("Arial", 12), bg="#f0f0f0")
size_label.pack()

size_entry = tk.Entry(root, textvariable=font_size_var, width=10)
size_entry.pack(pady=5)

# Pen color
pen_color = "#000000"

color_btn = tk.Button(root, text="Pick Pen Color", command=choose_color,
                      bg=pen_color, fg="white", width=15)
color_btn.pack(pady=10)

# Generate button
generate_btn = tk.Button(root, text="Generate Handwriting",
                         command=generate_handwriting,
                         bg="#4CAF50", fg="white",
                         font=("Arial", 13, "bold"), width=25)
generate_btn.pack(pady=10)

# Status message
status_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
status_label.pack()

root.mainloop()
