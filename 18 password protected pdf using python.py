import pikepdf

old_pdf = pikepdf.Pdf.open("Software License Agreement.pdf")

no_extr = pikepdf.Permissions(extract=False)

old_pdf.save("pro_new.pdf",
             encryption=pikepdf.Encryption(user="12345",
                                           owner="haider",
                                           allow=no_extr))
