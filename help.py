import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

class Help:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0") 
        
        title_lbl = Label(self.root, text="HELP DESK", font=("times new roman", 24, "bold"), bg="salmon", fg="mediumblue")
        title_lbl.place(x=0, y=0, width=1366, height=45)
        
        img1 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (14).jpg")
        img1 = img1.resize((1366,768), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=55, width=1366, height=700)

        dep_label = Label(self.root, text="Email: bit23cs79@bit.ac.in", font=("times new roman", 50, "bold"), bg="lavenderblush", fg="blue")
        dep_label.place(x=250,y=220)
        dep_label = Label(self.root, text="Email: bit23cs29@bit.ac.in", font=("times new roman", 50, "bold"), bg="lavenderblush", fg="blue")
        dep_label.place(x=250,y=320)
        dep_label = Label(self.root, text="Email: bit23cs49@bit.ac.in", font=("times new roman", 50, "bold"), bg="lavenderblush", fg="blue")
        dep_label.place(x=250,y=420)

if __name__ == "__main__":
    root = tk.Tk()
    obj = Help(root)
    root.mainloop()
