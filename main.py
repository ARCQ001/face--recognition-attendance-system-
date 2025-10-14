import tkinter as tk
from tkinter import *
import tkinter.messagebox
from PIL import Image, ImageTk
import tkinter
from student import Student
import os
from time import strftime
from datetime import datetime
from train import Train
from face_recognition import Face_Recognition 
from attendance import Attendance
from developer import Developer
from help import Help




class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0")  # Set window size for compatibility

        # Load and resize the images
        imga = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\IMG-20241226-WA0084.jpg")
        imga = imga.resize((300, 100), Image.LANCZOS)  # Adjusted header image size
        self.photoimga = ImageTk.PhotoImage(imga)

        # Display images
        f_lbl = Label(self.root, image=self.photoimga)
        f_lbl.place(x=0, y=0, width=300, height=100)

        img1 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (6).jpg")
        img1 = img1.resize((300, 100), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=320, y=0, width=300, height=100)

        img2 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\download (3).jpg")
        img2 = img2.resize((300, 100), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=640, y=0, width=300, height=100)
        
        
        img = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\IMG-20241226-WA0080.jpg")
        img = img.resize((300, 100), Image.LANCZOS)  # Adjusted header image size
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=960, y=0, width=300, height=100)
        

        # Background image
        img3 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (14).jpg")
        img3 = img3.resize((1366, 600), Image.LANCZOS)  # Adjusted background image size
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=100, width=1366, height=600)

        title_lbl = Label(bg_img, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE", font=("times new roman", 24, "bold"), bg="pink", fg="red")
        title_lbl.place(x=0, y=0, width=1366, height=45)

        #####    TIME ######
        def time():
            string = strftime("%H:%M:%S %p")
            lbl.config(text = string)
            lbl.after(1000, time)
            
        lbl = Label(title_lbl,font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        lbl.place(x=0,y=(-15),width=110,height=50)
        time()
            
        # Student button
        img4 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (1).jpeg")
        img4 = img4.resize((240, 180), Image.LANCZOS)  # Adjusted button image size
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img, image=self.photoimg4,command=self.student_detail, cursor="hand2")
        b1.place(x=50, y=70, width=240, height=180)

        b1_1 = Button(bg_img, text="Student Details",command=self.student_detail, cursor="hand2", font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=50, y=260, width=240, height=40)

        # Detect face button
        img5 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (13).jpg")
        img5 = img5.resize((240, 180), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.face_data)
        b2.place(x=370, y=70, width=240, height=180)

        b2_1 = Button(bg_img, text="Face Detection", cursor="hand2",command=self.face_data, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b2_1.place(x=370, y=260, width=240, height=40)

        # Attendance button
        img6 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\atten.jpg")
        img6 = img6.resize((240, 180), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b3 = Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance_data)
        b3.place(x=680, y=70, width=240, height=180)

        b3_1 = Button(bg_img, text="Attendance", cursor="hand2",command=self.attendance_data, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b3_1.place(x=680, y=260, width=240, height=40)

         # Help button
        img11 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (10).jpg")
        img11 = img11.resize((240, 180), Image.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b8 = Button(bg_img, image=self.photoimg11, cursor="hand2",command=self.help_data)
        b8.place(x=1000, y=70, width=240, height=180)

        b8_1 = Button(bg_img, text="Help", cursor="hand2",command=self.help_data, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b8_1.place(x=1000, y=260, width=240, height=40)

        # Train data button
        img7 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\download.jpg")
        img7 = img7.resize((240, 180), Image.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b4 = Button(bg_img, image=self.photoimg7, cursor="hand2",command=self.train_data)
        b4.place(x=50, y=320, width=240, height=180)

        b4_1 = Button(bg_img, text="Train Data", cursor="hand2",command=self.train_data, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b4_1.place(x=50, y=510, width=240, height=40)

        # Photos button
        img8 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (12).jpg")
        img8 = img8.resize((240, 180), Image.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b5 = Button(bg_img, image=self.photoimg8, cursor="hand2",command=self.open_img)
        b5.place(x=370, y=320, width=240, height=180)

        b5_1 = Button(bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b5_1.place(x=370, y=510, width=240, height=40)
        
        # Developer button
        img10 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\download (2).jpg")
        img10 = img10.resize((240, 180), Image.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b7 = Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer_data)
        b7.place(x=680, y=320, width=240, height=180)

        b7_1 = Button(bg_img, text="Developer", cursor="hand2",command=self.developer_data, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b7_1.place(x=680, y=510, width=240, height=40)

       # Exit button
        img9 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (11).jpg")
        img9 = img9.resize((240, 180), Image.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b6 = Button(bg_img, image=self.photoimg9, cursor="hand2",command=self.iExit)
        b6.place(x=1000, y=320, width=240, height=180)

        b6_1 = Button(bg_img, text="Exit", cursor="hand2",command=self.iExit, font=("times new roman", 14, "bold"), bg="darkblue", fg="white")
        b6_1.place(x=1000, y=510, width=240, height=40)
        
       
        
    ################funtion button###############
    
    def open_img(self):
        os.startfile("data")
            
    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure exit this project")
        if self.iExit>0:
            self.root.destroy()
        else:
            return
        
    def student_detail(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)
        
    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)
        
    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)
    
    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)
    
    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Help(self.new_window)


if __name__ == "__main__":
    root = tk.Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
