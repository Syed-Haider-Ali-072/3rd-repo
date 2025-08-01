from pdf2docx import Converter
old_pdf = "C:/Users/Tasawar Shah/Desktop/python projects/DLD Assignment 2.pdf"
new_doc = "dldldld.docx"
obj = Converter(old_pdf)
obj.convert(new_doc)
obj.close()
