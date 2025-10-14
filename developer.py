import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0") 

        title_lbl = Label(self.root, text="DEVELOPER", font=("times new roman", 35, "bold"), bg="yellow", fg="red")
        title_lbl.place(x=0, y=0, width=1400, height=40)

        bg_img = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (14).jpg")
        bg_img= bg_img.resize((1360,750), Image.LANCZOS)
        self.photobg_img = ImageTk.PhotoImage(bg_img)

        f_lbl = Label(self.root, image=self.photobg_img)
        f_lbl.place(x=0, y=45, width=1360, height=750)
        
        
        ###### FRAME 1 ########
        main_frame =Frame(root,bd=2,bg="dodgerblue")
        main_frame.place(x=15,y=150,width=400,height=400)

        img_top1 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (1).jpeg")
        img_top1= img_top1.resize((200,200), Image.LANCZOS)
        self.photoimg_top1 = ImageTk.PhotoImage(img_top1)

        f_lbl = Label(main_frame, image=self.photoimg_top1)
        f_lbl.place(x=100, y=30, width=200, height=200)
        
        dep_label = Label(main_frame, text="Hello!!! My Name is ANKITA SINGH", font=("times new roman", 12, "bold"), bg="dodgerblue")
        dep_label.place(x=20,y=250)
        dep_label = Label(main_frame, text="I am full stack developer", font=("times new roman", 12, "bold"), bg="dodgerblue")
        dep_label.place(x=20,y=280)
        
        
        ###### FRAME 2 ########
        main_frame =Frame(root,bd=2,bg="lavenderblush")
        main_frame.place(x=435,y=150,width=400,height=400)

        img_top2 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (1).jpeg")
        img_top2= img_top2.resize((200,200), Image.LANCZOS)
        self.photoimg_top2 = ImageTk.PhotoImage(img_top2)

        f_lbl = Label(main_frame, image=self.photoimg_top2)
        f_lbl.place(x=100, y=30, width=200, height=200)
        
        dep_label = Label(main_frame, text="Hello!!! My Name is AVINASH YADAV", font=("times new roman", 12, "bold"), bg="lavenderblush")
        dep_label.place(x=20,y=250)
        dep_label = Label(main_frame, text="I am front-end developer", font=("times new roman", 12, "bold"), bg="lavenderblush")
        dep_label.place(x=20,y=280)
        
        ###### FRAME 3 ########
        main_frame =Frame(root,bd=2,bg="aqua")
        main_frame.place(x=855,y=150,width=400,height=400)

        img_top3 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (1).jpeg")
        img_top3= img_top3.resize((200,200), Image.LANCZOS)
        self.photoimg_top3 = ImageTk.PhotoImage(img_top3)

        f_lbl = Label(main_frame, image=self.photoimg_top3)
        f_lbl.place(x=100, y=30, width=200, height=200)
        
        dep_label = Label(main_frame, text="Hello!!! My Name is ALOK MAURYA", font=("times new roman", 12, "bold"), bg="aqua")
        dep_label.place(x=20,y=250)
        dep_label = Label(main_frame, text="I am back-end developer", font=("times new roman", 12, "bold"), bg="aqua")
        dep_label.place(x=20,y=280)

if __name__ == "__main__":
    root = tk.Tk()
    obj = Developer(root)
    root.mainloop()
