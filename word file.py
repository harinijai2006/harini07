from tkinter import *
from tkinter import filedialog
from pypdf import PdfReader
from docx import Document

def count_words() : 
    name = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
            ("Supported files", "*.txt *.pdf *.docx"), 
            ("Text files", "*.txt")
            ("PDF files", "*.pdf")
            ("Words files", "*.docx")
        ]
    )

    if not name : 
        return

    if name.endswith(".pdf"):
        pdf = PdfReader(name)
        text = ""

        for page in pdf.pages :
            text += page_extract.text() or ""

    elif name.endswith(".docx") :
        doc = Document(name)
        text = ""

        for para in doc.paragrapghs :
            text += para.text + " "

    else :
        file = open(name, "r", encoding = "utf-8")
        text = file.read()
        file.close()

    words = text.split()
    count = len(words)

    result.config(text = "Total words :" + str(count))

window = Tk()
window.title("word count application")
window.geometry("450x300")

heading = label (
    window,
    text = "word count application",
    font = ("arial",18,"bold")
)
heading.Pack(pady = 25)

button = Botton (
    window,
    text = "Upload file",
    font = ("arial",14),
    command_count_words
)
button.pack(pady = 20)

result = Label (
    window,
    font=("arial",16)
    text = "Total words : 0"
)
result.pack(pady = 20)

window.mainloop()