
# Ask him for the link of the website that he wanna generate an qrcode image
# generate the image 
# ask the user if he wanna continue or wanna discontinue: if yes then do the same process again 
# If no then Terminate 

import qrcode

while True:
    ask = input("Would you like to generate a QR code? (yes/no): ").lower()
    if ask == "no":
        break
    else:
        generate = input("Please enter the URL you would like to generate a QR code for: ")
        qr = qrcode.make(generate)
        name_of_the_url= input("What would you like to name your QR code image? (Please avoid spaces in the filename. For example: GoogleQR or Google_QR.): ")
        qr.save(f"{name_of_the_url}.png")
        print(f"Your QR code image has been saved with the name: {name_of_the_url}")
        continue

    

