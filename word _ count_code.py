
import os
import pdfplumber
import fitz
from tkinter import *
from tkinter import filedialog
from pypdf import PdfReader
from docx import Document

selected_file = ""

def open_file(event=None):
    if selected_file:
        os.startfile(selected_file)

def count_words():

    global selected_file

    name = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
            ("Supported files", "*.txt *.pdf *.docx"),
            ("Text files", "*.txt"),
            ("PDF files", "*.pdf"),
            ("Word files", "*.docx")
        ]
    )

    if not name:
        return

    selected_file = name
    text = ""
    paragraphs = 0
    pages = 0
    tables = 0
    figures = 0

    if name.lower().endswith(".pdf"):

        pdf = PdfReader(name)
        pages = len(pdf.pages)

        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n\n"

        paragraphs = len([
            p for p in text.split("\n\n") if p.strip()
        ])

    
    elif name.lower().endswith(".docx"):

        doc = Document(name)

        paragraphs = len([
            p for p in doc.paragraphs if p.text.strip()
        ])

        tables = len(doc.tables)
        figures = len(doc.inline_shapes)

        text = " ".join(p.text for p in doc.paragraphs)

    else:

        with open(name, "r", encoding="utf-8") as file:
            text = file.read()

        paragraphs = len([
            p for p in text.split("\n\n") if p.strip()
        ])

    words = len(text.split())

    file_name.config(
        text=os.path.basename(name)
    )

    pages_result.config(text=str(pages))
    paragraph_result.config(text=str(paragraphs))
    table_result.config(text=str(tables))
    figure_result.config(text=str(figures))
    word_result.config(text=str(words))


def reset():
    global selected_file

    selected_file = ""

    file_name.config(text="No file selected")
    pages_result.config(text="0")
    paragraph_result.config(text="0")
    table_result.config(text="0")
    figure_result.config(text="0")
    word_result.config(text="0")

window = Tk()
window.title("Word Count Application")

window.geometry("750x600")

window.config(bg="#E6EAEB")

window.resizable(True, True)

heading = Label(
    window,
    text="WORD COUNT ANALYZER",
    font=("Arial", 24, "bold"),
    fg="#532443"
)
heading.pack(pady=20)


subheading = Label(
    window,
    text="Upload your document and analyze its content",
    font=("Times New Roman", 16, "italic"),
    fg="#64748B"
)
subheading.pack()

button = Button(
    window,
    text=" 📁 Choose File",
    font=("Arial", 13, "bold"),
    command=count_words,
    bg="darkblue",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=10,
    cursor="hand2"
)
button.pack(pady=20)

file_frame = Frame(
    window,
    bg="white",
    padx=15,
    pady=12
)
file_frame.pack(fill="x", padx=40)

Label(
    file_frame,
    text="SELECTED FILE:",
    font=("Arial", 10, "bold"),
    bg="white",
    fg="#64748B"
).pack(anchor="w")

file_name = Label(
    file_frame,
    text="No file selected",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#354057",
    cursor="hand2"
)
file_name.pack(anchor="w", pady=5)
file_name.bind("<Button-1>", open_file)

Label(
    window,
    text="DOCUMENT STATISTICS",
    font=("Arial", 15, "bold"),
    fg="#172554"
).pack(pady=20)


# Dashboard Cards

card_frame = Frame(
    window,
    bg="#F1F5F9"
)
card_frame.pack(pady=5)


def create_card(parent, title, color, row, column):

    card = Frame(
        parent,
        bg="white",
        width=190,
        height=105,
        highlightbackground="#CBD5E1",
        highlightthickness=1
    )

    card.grid(row=row, column=column, padx=10, pady=10)
    card.pack_propagate(False)

    Label(
        card,
        text=title,
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#64748B"
    ).pack(pady=(15, 5))

    result = Label(
        card,
        text="0",
        font=("Arial", 24, "bold"),
        bg="white",
        fg=color
    )

    result.pack()

    return result


word_result = create_card(
    card_frame, "TOTAL WORDS", "#273C68", 0, 0
)

paragraph_result = create_card(
    card_frame," PRAGRAPHS", "#16A34A", 0, 1
)

pages_result = create_card(
    card_frame, "TOTAL PAGES", "#7A39B8", 0, 2
)

table_result = create_card(
    card_frame, "TOTAL TABLES", "#2B7034", 1, 0
)

figure_result = create_card(
    card_frame, "TOTAL IMAGES", "#C06890", 1, 1
)


# Reset Button

reset_button = Button(
    window,
    text="Reset",
    font=("Arial", 11, "bold"),
    command=reset,
    bg="#D497B9",
    fg="white",
    relief="flat",
    padx=25,
    pady=8,
    cursor="hand2"
)
reset_button.pack(pady=20)


window.mainloop()



