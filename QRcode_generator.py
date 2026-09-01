import qrcode

data = input("Enter the text or link: ")

qr = qrcode.make(data)

qr.save("my_qr_code.png")

print("QR Code created successfully!")
