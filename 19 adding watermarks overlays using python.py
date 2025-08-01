from pikepdf import Pdf,Page,Rectangle

old_pdf1 = Pdf.open("23108369_Syed Haider Ali-Szabist-isb.pdf.4.pdf")

old_pdf2 = Pdf.open("Software License Agreement.pdf")

des_page = Page(old_pdf1.pages[0])

sur_page = Page(old_pdf2.pages[0])

des_page .add_overlay(sur_page,Rectangle(0,0,500,500))

old_pdf1.save("new__pdf.pdf")