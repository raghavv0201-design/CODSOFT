from PIL import Image

# load image
img = Image.open("test.jpg")

# get image details
width, height = img.size

print("Image processed successfully.")

# simple caption logic
if width > height:
    print("Caption: This image is a landscape photo.")
elif height > width:
    print("Caption: This image is a portrait photo.")
else:
    print("Caption: This image is a square image.")