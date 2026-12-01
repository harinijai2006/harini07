from pypdf import PdfReader
from docx import Document

name = input("enter file name : ")

if name.endswith(".pdf") :
    pdf = PdfReader(name)
    text = ""
    
    for page in pdf.pages : 
        text += page.extract_text() or ""

elif name.endswith(".docx") :
    doc = Document(name)
    text = ""
    
    for para in doc.paragraphs : 
        text += para.text + " "

elif name.endswith(".doc") :
    print("Please save DOC as DOCX")
    text = ""

else :
    file = open(name, "r", encoding = "utf-8")
    text = file.read()
    file.close()

words = text.split()
count = len(words)
print("Total words : ", count)