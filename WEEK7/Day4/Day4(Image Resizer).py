#image resizer
from PIL import Image
file_name=r"C:\Users\harsh\Pictures\Picture1.jpg"
img=Image.open(file_name)
h=int(input())
w=int(input())
resized_image=img.resize((h,w))
resized_file_ex="resized_image.jpg"
resized_image.save(resized_file_ex)
print(f"✅ Image saved as {resized_file_ex}")