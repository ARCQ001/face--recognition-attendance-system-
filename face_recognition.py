import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0") 

        title_lbl = Label(self.root, text="Face Recognition", font=("times new roman", 35, "bold"), bg="salmon", fg="red")
        title_lbl.place(x=0, y=0, width=1366, height=45)
        
       
        img_left = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\images (4).jpg")
        img_left = img_left.resize((600,600), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)


        f_lbl = Label(self.root, image=self.photoimg_left)
        f_lbl.place(x=0, y=50, width=700, height=600)
        
        img_right = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\Face Recognition\download.jpeg")
        img_right = img_right.resize((600,600), Image.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)


        f_lbl = Label(self.root, image=self.photoimg_right)
        f_lbl.place(x=600, y=50, width=700, height=600)
        
        b1_1 = Button(f_lbl, text="Face Recognition", cursor="hand2",command=self.face_recog, font=("times new roman", 25, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=200, y=500, width=300, height=80)
    
    ####ATTENDANCE################
    def mark_attendance(self,i,r,n,d):
        with open("attendance.csv","r+") as f:
            myDatalist=f.readlines()
            name_list=[]
            for line in myDatalist:
                entry=line.split((","))
                name_list.append(entry[0])
            if((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list) ):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")
                messagebox.showinfo("Success","Student's attendance successfully marked") 
                                                             
            else:
                 return
    # face recognition
    def face_recog(self):
        def draw_boundry(img,classifier,scaleFactor,minNeighbours,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbours)

            coord=[]

            for(x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict=clf.predict(gray_image[y:y+h,x:x+w])
                confidence=int((100*(1-predict/300)))

                conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                my_cursor=conn.cursor()

                my_cursor.execute("select Name from student where College_id="+str(id))
                n=my_cursor.fetchone()
                n="+".join(n)  if n else "Unknown"
                my_cursor.execute("select Roll from student where College_id="+str(id))
                r=my_cursor.fetchone()
                r="+".join(r)  if r else "Unknown"

                my_cursor.execute("select Dep from student where College_id="+str(id))
                d=my_cursor.fetchone()
                d="+".join(d)  if d else "Unknown"
                
                my_cursor.execute("select College_id from student where College_id="+str(id))
                i=my_cursor.fetchone()
                i="+".join(i)  if i else "Unknown"

                if confidence>77:
                    cv2.putText(img,f"ID:{i}",(x,y-90),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,0,0),3)
                    cv2.putText(img,f"Roll:{r}",(x,y-65),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,0,0),3)
                    cv2.putText(img,f"Name:{n}",(x,y-40),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,0,0),3)
                    cv2.putText(img,f"Dep:{d}",(x,y-15),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,0,0),3)
                   
                    self.mark_attendance(i,r,n,d)
                    
                    
                    
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-15),cv2.FONT_HERSHEY_COMPLEX,0.8,(0,0,255),3)

                coord=[x,y,w,y]
            return coord
        def recognize(img,clf,faceCascade):
            coord=draw_boundry(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img  

        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap=cv2.VideoCapture(0)

        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to Face Recognition",img)
            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = tk.Tk()
    obj = Face_Recognition(root)
    root.mainloop()
