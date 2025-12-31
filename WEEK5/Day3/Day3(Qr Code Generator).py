#Qrcode generator
import qrcode
source_path = r"C:\Users\harsh\Documents"
qr=source_path + r"\qrcode.png"
q=input("Enter the text you want to convert into QR code: ")
qrcode.make(q).save(qr)