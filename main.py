import tkinter as tk
import time 
from PIL import Image,ImageTk


root=tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("900x900")



image_paths=[
    r"C:\Users\nehas\Desktop\Album\img1.jpg",
    r"C:\Users\nehas\Desktop\Album\img2.jpg",
    r"C:\Users\nehas\Desktop\Album\img3.jpg",
    r"C:\Users\nehas\Desktop\Album\img4.jpg",
    r"C:\Users\nehas\Desktop\Album\img5.jpg",
    r"C:\Users\nehas\Desktop\Album\img6.jpg",
    r"C:\Users\nehas\Desktop\Album\img7.jpg",
]

image_size=(700,700)
Images=[]
for path in image_paths:
    img=Image.open(path)
    img=img.resize(image_size)
    Images.append(img)

final_images=[]
for img in Images:
    photo=ImageTk.PhotoImage(img)
    final_images.append(photo)

image_label=tk.Label(root)
image_label.pack(pady=30)

def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image=photo
        root.update()
        time.sleep(2)


play_button=tk.Button(
    root,
    text="Play the sledeshow",
    font=("Arial",17),
    command=start_slideshow
)

play_button.pack(pady=40)

root.mainloop()
