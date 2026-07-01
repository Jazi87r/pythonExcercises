import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

def upload_image():
    file_path = filedialog.askopenfilename()
    if file_path:
        image = Image.open(file_path)
        image = image.resize((300, 300))  # Resize for display
        img_tk = ImageTk.PhotoImage(image)
        label_img.config(image=img_tk)
        label_img.image = img_tk
        label_result.config(text="Best Individual: (Placeholder)")

root = tk.Tk()
root.title("Genetic Algorithm Image Matcher")

btn_upload = tk.Button(root, text="Upload Image", command=upload_image)
btn_upload.pack()

label_img = tk.Label(root)
label_img.pack()

label_result = tk.Label(root, text="Best Individual: ")
label_result.pack()

root.mainloop()
