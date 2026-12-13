import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Student:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0") # Load and resize the images
        
        img = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\IMG-20241226-WA0079.jpg")
        img = img.resize((300, 100), Image.LANCZOS)  # Adjusted header image size
        self.photoimg = ImageTk.PhotoImage(img)
        
        #######################variables####################
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_id=StringVar()
        self.var_roll=StringVar()
        self.var_name=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        
        
        
        # Load and resize the images
        imga = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\images (1).jpeg")
        imga = imga.resize((300, 100), Image.LANCZOS)  # Adjusted header image size
        self.photoimga = ImageTk.PhotoImage(imga)

        # Display images
        f_lbl = Label(self.root, image=self.photoimga)
        f_lbl.place(x=0, y=0, width=300, height=100)

        img1 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (1).jpeg")
        img1 = img1.resize((300, 100), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=320, y=0, width=300, height=100)

        img2 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (2).jpeg")
        img2 = img2.resize((300, 100), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=640, y=0, width=300, height=100)
        
        
        img = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\download (3).jpeg")
        img = img.resize((300, 100), Image.LANCZOS)  # Adjusted header image size
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=960, y=0, width=300, height=100)



         # Background image
        img3 = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\IMG-20241226-WA0079.jpg")
        img3 = img3.resize((1400, 600), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=100, width=1400, height=1000)

        title_lbl = Label(bg_img, text="STUDENT MANAGEMENT SYSTEM SOFTWARE", font=("times new roman", 35, "bold"), bg="yellow", fg="red")
        title_lbl.place(x=0, y=0, width=1400, height=40)


        main_frame =Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1400,height=600)

        #left side level frame

        Left_frame=LabelFrame(main_frame,bd=2,bg="bisque",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=600,height=1500)
        
        img_left = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\IMG-20241226-WA0080.jpg")
        img_left = img_left.resize((600,100), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)


        f_lbl = Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=0, y=0, width=600, height=100)
        
        # current course 
        # Current Course 
        current_course_frame = LabelFrame(Left_frame, bd=2, bg="bisque", relief=RIDGE, text="Current Course", font=("times new roman", 12, "bold"))
        current_course_frame.place(x=5, y=100, width=590, height=130)

# Department
        dep_label = Label(current_course_frame, text="Department", font=("times new roman", 12, "bold"), bg="aqua")
        dep_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        dep_combo = ttk.Combobox(current_course_frame,textvariable=self.var_dep, font=("times new roman", 12, "bold"), state="readonly", width=17)
        dep_combo['values'] = ("Select Department", "Computer Science", "IT", "DS", "AILM")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=10, pady=5, sticky=W)

# Course
        course_label = Label(current_course_frame, text="Course", font=("times new roman", 12, "bold"), bg="aqua")
        course_label.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        course_combo = ttk.Combobox(current_course_frame,textvariable=self.var_course, font=("times new roman", 13, "bold"), state="readonly", width=17)
        course_combo['values'] = ("Select Course", "B.Tech", "Diploma", )
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=10, pady=5, sticky=W)

# Year 
        year_label = Label(current_course_frame, text="Year", font=("times new roman", 12, "bold"), bg="aqua")
        year_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)

        year_combo = ttk.Combobox(current_course_frame,textvariable=self.var_year, font=("times new roman", 13, "bold"), state="readonly", width=17)
        year_combo['values'] = ("Select Year", "1st","2nd","3rd","4th")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=10, pady=5, sticky=W)

# Semester
        semester_label = Label(current_course_frame, text="Semester", font=("times new roman", 12, "bold"), bg="aqua")
        semester_label.grid(row=1, column=2, padx=10, pady=5, sticky=W)

        semester_combo = ttk.Combobox(current_course_frame,textvariable=self.var_semester, font=("times new roman", 13, "bold"), state="readonly", width=17)
        semester_combo['values'] = ("Select Semester", "1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th")
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        # class student informatiom
        class_Student_frame = LabelFrame(Left_frame, bd=2, bg="bisque", relief=RIDGE, text="Class Student Information", font=("times new roman", 12, "bold"))
        class_Student_frame.place(x=5, y=240, width=590, height=265)
        
        #college id
        collegeId_label = Label(class_Student_frame, text="CollegeID:", font=("times new roman", 13, "bold"), bg="aqua")
        collegeId_label.grid(row=0, column=0, padx=10, sticky=W)

        collegeID_entry=ttk.Entry(class_Student_frame,textvariable=self.var_id, width=15,font=("times new roman",13,"bold"))
        collegeID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

         #Roll No
        roll_no_label = Label(class_Student_frame, text="Roll No:", font=("times new roman", 13, "bold"), bg="aqua")
        roll_no_label.grid(row=0, column=2, padx=10,pady=5, sticky=W)

        roll_no__entry=ttk.Entry(class_Student_frame,textvariable=self.var_roll, width=15,font=("times new roman",13,"bold"))
        roll_no__entry.grid(row=0,column=3,padx=10,pady=5,sticky=W) 
         
        # Student name
        studentName_label = Label(class_Student_frame, text="Student Name:", font=("times new roman", 13, "bold"), bg="aqua")
        studentName_label.grid(row=1, column=0, padx=10,pady=5, sticky=W)

        studentName_entry=ttk.Entry(class_Student_frame,textvariable=self.var_name, width=15,font=("times new roman",13,"bold"))
        studentName_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #DOB
        dob_label = Label(class_Student_frame, text="DOB:", font=("times new roman", 13, "bold"), bg="aqua")
        dob_label.grid(row=1, column=2, padx=10,pady=5, sticky=W)

        dob_entry=ttk.Entry(class_Student_frame,textvariable=self.var_dob, width=15,font=("times new roman",13,"bold"))
        dob_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)
       
        #Email
        email_label = Label(class_Student_frame, text="Email:", font=("times new roman", 13, "bold"), bg="aqua")
        email_label.grid(row=2, column=0, padx=10,pady=5, sticky=W)

        email_entry=ttk.Entry(class_Student_frame,textvariable=self.var_email, width=15,font=("times new roman",13,"bold"))
        email_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #Phone no
        phone_label = Label(class_Student_frame, text="Phone No:", font=("times new roman", 13, "bold"), bg="aqua")
        phone_label.grid(row=2, column=2, padx=10,pady=5, sticky=W)

        phone_entry=ttk.Entry(class_Student_frame,textvariable=self.var_phone, width=15,font=("times new roman",13,"bold"))
        phone_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        #radio button
        self.var_radio=StringVar()
        radiobtn1=ttk.Radiobutton(class_Student_frame,variable=self.var_radio,text="take a photo sample",value="Yes")
        radiobtn1.grid(row=5,column=0)
        
        
        radiobtn2=ttk.Radiobutton(class_Student_frame,variable=self.var_radio, text="No photo sample",value="No")
        radiobtn2.grid(row=5,column=1)

        #buttons frame
        btn_frame=Frame(class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=140,width=700,height=50)

        save_btn=Button(btn_frame,text="Save",command=self.add_data ,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete", command=self.delete_data,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset", command=self.reset_data,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        btn_frame1=Frame(class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=180,width=715,height=35)

        take_photo_btn=Button(btn_frame1,command=self.generate_dataset,text="Take photo Sample",width=28,font=("times new roman",13,"bold"),bg="blue",fg="white")
        take_photo_btn.grid(row=0,column=0)
    
        update_photo_btn=Button(btn_frame1,text="Update Photo Sample",width=28,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_photo_btn.grid(row=0,column=1)

        
        #right side level frame 
        Right_frame=LabelFrame(main_frame,bd=3,bg="bisque",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=620,y=10,width=700,height=580)

        img_right = Image.open(r"C:\Users\ankita singh\OneDrive\Pictures\Saved Pictures\IMG-20241226-WA0079.jpg")
        img_right = img_right.resize((600,100), Image.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)


        f_lbl = Label(Right_frame, image=self.photoimg_right)
        f_lbl.place(x=5, y=0, width=600, height=100)

        #Search System

        Search_frame = LabelFrame(Right_frame, bd=2, bg="white", relief=RIDGE, text="Search System", font=("times new roman", 12, "bold"))
        Search_frame.place(x=5, y=100, width=600, height=70)

        search_label = Label(Search_frame, text="Search By:", font=("times new roman", 15, "bold"), bg="red",fg="white")
        search_label.grid(row=0, column=0, padx=10,pady=5, sticky=W)

        search_combo = ttk.Combobox(Search_frame, font=("times new roman", 13, "bold"), state="readonly", width=10)
        search_combo['values'] = ("Select ", "Roll_No","Phone_No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)

        search_entry=ttk.Entry(Search_frame,width=15,font=("times new roman",13,"bold"))
        search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        search_btn=Button(Search_frame,text="Search",width=8,font=("times new roman",13,"bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=4)

        showAll_btn=Button(Search_frame,text="Show ALL",width=8,font=("times new roman",13,"bold"),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4,padx=4)

        # table frame
        table_frame =Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=5, y=180, width=600, height=350)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,column=("dep","course","year","sem","id","roll","name","dob","email","phone","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="College_Id")
        self.student_table.heading("roll",text="Roll_No")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("dob",text="DOB")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("phone",text="Phone")
        self.student_table.heading("photo",text="Photo")
        self.student_table["show"]="headings"

        self.student_table.column("dep",width=100)
        self.student_table.column("course",width=100)
        self.student_table.column("year",width=100)
        self.student_table.column("sem",width=100)
        self.student_table.column("id",width=100)
        self.student_table.column("roll",width=100)
        self.student_table.column("name",width=100)
        self.student_table.column("dob",width=100)
        self.student_table.column("email",width=100)
        self.student_table.column("phone",width=100)
        self.student_table.column("photo",width=150)


        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

######################### function declaration########################

    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":           
                messagebox.showerror("Error","All Feild are required")
        else:
             try:
                 conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                 my_cursor=conn.cursor()
                 my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                        
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_id.get(),
                        self.var_roll.get(),
                        self.var_name.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_radio.get()
                                                                                                                                                    

            ))
                 
                 conn.commit()
                 self.fetch_data()
                 conn.close()
                 messagebox.showinfo("Success","Student detail has been added Successfully")
             except Exception as es:
                     messagebox.showerror("Error",f"Due to :{str(es)}")
        
        ############fetch data#####################
    def fetch_data(self):
                        conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                        my_cursor=conn.cursor()
                        my_cursor.execute("select * from student")
                        data=my_cursor.fetchall()
                        
                        if len(data)!=0:
                                self.student_table.delete(*self.student_table.get_children())
                                for i in data:
                                        self.student_table.insert("",END,values=i)
                                conn.commit()
                        conn.close()                
                        
    ############### get cursor########################
    def get_cursor(self,event=""):
         cursor_focus=self.student_table.focus()
         content=self.student_table.item(cursor_focus)
         data=content["values"]
         
         self.var_dep.set(data[0])
         self.var_course.set(data[1]),
         self.var_year.set(data[2]),
         self.var_semester.set(data[3]),
         self.var_id.set(data[4]),   
         self.var_roll.set(data[5]),
         self.var_name.set(data[6]),
         self.var_dob.set(data[7]),
         self.var_email.set(data[8]),
         self.var_phone.set(data[9]),
         self.var_radio.set(data[10])
    ################ update function#########
    def update_data(self):
            if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":           
                messagebox.showerror("Error","All Feilds are required")
            else:
                try:
                        update=messagebox.askyesno("Update","Do you want to update this student details")
                        if update>0:
                                    conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                                    my_cursor=conn.cursor()
                                    my_cursor.execute("update student set Dep=%s,Course=%s,Year=%s,Semester=%s,Roll=%s,Name=%s,Dob=%s,Email=%s,Phone=%s,PhotoSample=%s where College_id=%s",(
                                            self.var_dep.get(),
                                            self.var_course.get(),
                                            self.var_year.get(),
                                            self.var_semester.get(),
                                            self.var_roll.get(),
                                            self.var_name.get(),
                                            self.var_dob.get(),
                                            self.var_email.get(),
                                            self.var_phone.get(),
                                            self.var_radio.get(),
                                            self.var_id.get()         
                                    ))
                        else:
                                    if not update:
                                            return
                        messagebox.showinfo("Success","Student detail successfully update completed") 
                                                             
                        conn.commit()
                        self.fetch_data()
                        conn.close()
                except Exception as es:
                    messagebox.showerror("Error",f"Due to:{str(es)}")

    ############ DELETE FUNCTION########
    def delete_data(self):
            if self.var_id.get()=="":
                    messagebox.showerror("Error","College id must be required")                      
            else:
                try:
                           delete=messagebox.askyesno("Student delete page","Do you want to delete the student")
                           if delete>0: 
                                    conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                                    my_cursor=conn.cursor()
                                    sql="delete from student where college_id=%s"
                                    val=(self.var_id.get(),)
                                    my_cursor.execute(sql,val)
                           else:
                                   if not delete:
                                           return 
                           conn.commit()
                           self.fetch_data()
                           conn.close()
                           messagebox.showinfo("Delete","Successfully deleted student details")
                except Exception as es:
                  messagebox.showerror("Error",f"Due to:{str(es)}")
                  
################ reset##########################
    def reset_data(self):
             self.var_dep.set("Select Department"),
             self.var_course.set("Select Course"),
             self.var_year.set("Select Year"),
             self.var_semester.set("Select Semester"),
             self.var_id.set(""),
             self.var_roll.set(""),
             self.var_name.set(""),
             self.var_dob.set(""),
             self.var_email.set(""),
 
    ################ GENERATE DATA SET OR TAKEPHOTO SAMPLE######################
    def generate_dataset(self):
            if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":           
                messagebox.showerror("Error","All Feilds are required")
            else:
                try:
                    conn=mysql.connector.connect(host="localhost",username="root",password=os.environ.get("DB_PASSWORD", ""),database="face_recogniser")
                    my_cursor=conn.cursor()
                    my_cursor.execute("select * from student")
                    myresult=my_cursor.fetchall()
                    id=0
                    for x in myresult:
                            id+=1
                    my_cursor.execute("update student set Dep=%s,Course=%s,Year=%s,Semester=%s,Roll=%s,Name=%s,Dob=%s,Email=%s,Phone=%s,PhotoSample=%s where College_id=%s",(
                                self.var_dep.get(),
                                self.var_course.get(),
                                self.var_year.get(),
                                self.var_roll.get(),
                                self.var_name.get(),
                                self.var_semester.get(),
                                self.var_dob.get(),
                                self.var_email.get(),
                                self.var_phone.get(),
                                self.var_radio.get(),
                                self.var_id.get()==id+1         
                           ))
                    conn.commit()
                    self.fetch_data()
                    self.reset_data()
                    conn.close()                                                                                                                    
    
                    
         
    #######load predefinted data on face frontal from opencv#####
            
                    face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
             
                    def face_cropped(img):
                        gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                        faces=face_classifier.detectMultiScale(gray,1.3,5)
                        #scaling factor=1.3
                        #Minimum Neighbor=5
                     
                     
                        for(x,y,w,h) in faces:
                                face_cropped=img[y:y+h,x:x+w]
                                return face_cropped
                    cap=cv2.VideoCapture(0)
                    img_id=0
                    while True:
                        ret,my_frame=cap.read()
                        if face_cropped(my_frame) is not None:
                                img_id+=1
                                face=cv2.resize(face_cropped(my_frame),(450,450))
                                face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                                file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
                                cv2.imwrite(file_name_path,face)
                                cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                                cv2.imshow("Cropped Face",face)
                     
                        if cv2.waitKey(1)==13 or int(img_id)==100:
                                break
                    cap.release()
                    cv2.destroyAllWindows()
                    messagebox.showinfo("Result","Generating data sets completed!!!!")
             
                except Exception as es:
                   messagebox.showerror("Error",f"Due to:{str(es)}")   
             
             
                
if __name__ == "__main__":
    root = tk.Tk()
    obj = Student(root)
    root.mainloop()
