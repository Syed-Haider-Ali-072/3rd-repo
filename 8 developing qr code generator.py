#  simple qr code code
# import qrcode
# img= qr.make("haiderali")
# img.save("haidr ali testing.png")

# Advance qr code 
#
#import qrcode
#from PIL import Image
#
#qr=qrcode.QRCode(version=1,
#                error_corrections=qrcode.constants.ERROR_CORRECT_H,
#                box_size=20,border=6,)
#qr.add_data("haider ali")
#qr.make(fit=True)
#img=qr.make_image(fill_color="purple",back_color="white")
#img.save("HBD from Haider.png")



import qrcode
from PIL import Image

# Create QR code instance without specifying the version
qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,
    border=6
)

# Add data to the QR code
data = (
    "ITS MY GURIA KA BIRTHDAY.... ✨🥁🍰❣️\n"
    "https://gifft.me/o/d/be5y1sabs17prc0g7yeh3h3h"
    
)

qr.add_data(data)
qr.make(fit=True)

# Create an image of the QR code
img = qr.make_image(fill_color="purple", back_color="white")

# Save the image
img.save("HBD_from_Haider.png")
