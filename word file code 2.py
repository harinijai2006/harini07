import os
from tkinter import *
from tkinter import filedialog
from pypdf import PdfReader
from docx import Document

selected_file = ""

def open_file(event):
    os.startfile(selected_file)
    name = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
             
            ("Supported files", "*.txt *.pdf *.docx"), 
            ("Text files", "*.txt"),
            ("PDF files", "*.pdf"),
            ("Words files", "*.docx")
        ]
    )

    if not name : 
            return
    global selected_file
    selected_file = name

    text = ""
    paragraphs = 0
    pages = 0
    tables = 0
    figures = 0

    if name.lower().endswith(".pdf"):
        pdf = PdfReader(name)
        pages = len(pdf.pages)
        text = ""

        for page in pdf.pages :
            text += (page.extract_text() or "") + "\n\n"

        paragraphs = len([
            p for p in text.split("\n\n") if p.strip()
        ])
        
    elif name.lower().endswith(".docx") :
        doc = Document(name)

        paragraphs = len([
            p for p in doc.paragraphs if p.text.strip()
        ])

        tables = len(doc.tables)
        figures = len(doc.inline_shapes)

        text = " ".join(p.text for p in doc.paragraphs)

    else :
        with open(name, "r", encoding="utf-8") as file:
            text = file.read()

        paragraphs = len([
            p for p in text.split("\n\n") if p.strip()
        ])
       
    words = len(text.split())

    file_name.config(
        text="File Name: " + os.path.basename(name)
    )

    pages_result.config(text="Total Pages: " + str(pages))
    paragraph_result.config(text="Total Paragraphs: " + str(paragraphs))
    table_result.config(text="Total Tables: " + str(tables))
    figure_result.config(text="Total Figures / Images: " + str(figures))

    word_result.config(
        text="Total Words: " + str(words)
    )

window = Tk()
window.title(" python word count")
window.geometry("500x300")
window.config(bg = "lightblue")

heading = Label (
    window,
    text = "word count application",
    font = ("arial",22,"bold"),
    bg="lightblue",
    fg="darkblue"
)
heading.pack(pady=30)

button = Button (
    window,
    text = "Upload file",
    font = ("arial",16),
    command = count_words,
    bg="darkblue",
    fg="white"

)
button.pack(pady = 20, padx=10)

file_name = Label(
    window,
    text="File Name: ",
    font=("arial", 16,"bold"),
    bg="lightblue"
)
file_name.pack(pady=10)
file_name.bind("<Button-1>", open_file)

pages_result = Label(
    window,
    text="Total Pages: 0",
    font=("Arial", 14),
    bg="lightblue"
)
pages_result.pack(pady=5)

paragraph_result = Label(
    window,
    text="Total Paragraphs: 0",
    font=("Arial", 14),
    bg="lightblue"
)
paragraph_result.pack(pady=5)

table_result = Label(
    window,
    text="Total Tables: 0",
    font=("Arial", 14),
    bg="lightblue"
)
table_result.pack(pady=5)

figure_result = Label(
    window,
    text="Total Figures / Images: 0",
    font=("Arial", 14),
    bg="lightblue"
)
figure_result.pack(pady=5)

word_result = Label(
    window,
    text="Total Words: 0",
    font=("arial", 18),
    bg="lightblue"
)
word_result.pack(pady=10)

window.mainloop()


