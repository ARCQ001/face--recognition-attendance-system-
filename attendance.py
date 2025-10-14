import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

mydata=[]
class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.geometry("1366x768+0+0") 
        
        #### VARABLES
        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_department=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()
        
        
        # Display images
        img = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\face recognition\download (3).jpeg")
        img = img.resize((650, 200), Image.LANCZOS)  # Adjusted header image size
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=5, y=0, width=650, height=200)

        img1 = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\face recognition\download (2).jpeg")
        img1 = img1.resize((650, 200), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=660, y=0, width=650, height=200)  
        
        ############ TITLE ########
        title_lbl = Label(self.root, text="STUDENT ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 35, "bold"), bg="yellow", fg="red")
        title_lbl.place(x=0, y=150, width=1366, height=45)   
        
        ######### FRAME #############
        main_frame =Frame(self.root,bd=2,bg="red")
        main_frame.place(x=5,y=200,width=1400,height=600)

        #left side level frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="cornsilk",relief=RIDGE,text="Student Information",font=("times new roman",12,"bold"))
        Left_frame.place(x=0,y=5,width=605,height=500)
        
        img_left = Image.open(r"C:\Users\ankita singh\OneDrive\Desktop\face recognition\images (1).jpeg")
        img_left = img_left.resize((550,240), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl = Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=15, y=5, width=550, height=240)
        
        ################ CLASS ##################
        left_frame = LabelFrame(Left_frame, bd=2, bg="cornsilk", relief=RIDGE, font=("times new roman", 12, "bold"))
        left_frame.place(x=5, y=200, width=590, height=300)
        
        ##############Student ID####################
        employee_id_label = Label(left_frame, text="Student ID:", font=("times new roman", 13, "bold"), bg="aqua")
        employee_id_label.grid(row=0, column=0, padx=5, sticky=W)
        
        employee_id_entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_id,font=("times new roman",13,"bold"))
        employee_id_entry.grid(row=0,column=1,padx=5,pady=5,sticky=W)
        
        ########### Roll No #######
        roll_no_label = Label(left_frame, text="Roll No:", font=("times new roman", 13, "bold"), bg="aqua")
        roll_no_label.grid(row=0, column=2, padx=5,pady=5, sticky=W)

        roll_no__entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_roll,font=("times new roman",13,"bold"))
        roll_no__entry.grid(row=0,column=3,padx=5,pady=5,sticky=W) 
        
        # Student name
        studentName_label = Label(left_frame, text="Student Name:", font=("times new roman", 13, "bold"), bg="aqua")
        studentName_label.grid(row=1, column=0, padx=5,pady=5, sticky=W)

        studentName_entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_name,font=("times new roman",13,"bold"))
        studentName_entry.grid(row=1,column=1,padx=5,pady=5,sticky=W)
        
        ############## DEPARTMENT ################
        department_label = Label(left_frame, text="Department:", font=("times new roman", 13, "bold"), bg="aqua")
        department_label.grid(row=1, column=2, padx=5, sticky=W)
        department_entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_department,font=("times new roman",13,"bold"))
        department_entry.grid(row=1,column=3,padx=5,pady=5,sticky=W)
        
        ############### TIME #############
        time_label = Label(left_frame, text="Time:", font=("times new roman", 13, "bold"), bg="aqua")
        time_label.grid(row=2, column=0, padx=5, sticky=W)
        
        time_entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_time,font=("times new roman",13,"bold"))
        time_entry.grid(row=2,column=1,padx=5,pady=5,sticky=W)
        
         ############### DATE #############
        date_label = Label(left_frame, text="Date:", font=("times new roman", 13, "bold"), bg="aqua")
        date_label.grid(row=2, column=2, padx=5, sticky=W)

        date_entry=ttk.Entry(left_frame, width=15,textvariable=self.var_atten_date,font=("times new roman",13,"bold"))
        date_entry.grid(row=2,column=3,padx=5,pady=5,sticky=W)
        
        ############ ATTENDANCE STATUS ############
        attendance_label = Label(left_frame, text="Attendance Status", font=("times new roman", 12, "bold"), bg="aqua")
        attendance_label.grid(row=3, column=0)
        self.atten_status = ttk.Combobox(left_frame, textvariable=self.var_atten_attendance,font=("times new roman", 13, "bold"), state="readonly", width=17)
        self.atten_status['values'] = ("Status", "Prsent","Absent")
        self.atten_status.current(0)
        self.atten_status.grid(row=3, column=1, padx=5, pady=5, sticky=W)
        
        #buttons frame
        btn_frame=Frame(left_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=200,width=590,height=50)

        import_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        import_btn.grid(row=0,column=0)

        export_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        export_btn.grid(row=0,column=1)

        update_btn=Button(btn_frame,text="Update",width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=14,font=("times new roman",13,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)
            
        
         #right side level frame 
        Right_frame=LabelFrame(main_frame,bd=3,bg="seashell",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=610,y=5,width=650,height=500)

        right_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="seashell")
        right_frame.place(x=5,y=5,width=630,height=480)
        
        ########## scroll###############
        scroll_x=ttk.Scrollbar(right_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(right_frame,orient=VERTICAL)
        
        self.AttendanceReportTable=ttk.Treeview(right_frame,column=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)        
        scroll_y.pack(side=RIGHT,fill=Y)
        
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        
        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll NO")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")
        
        self.AttendanceReportTable["show"]="headings"
        
        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)
        
        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        
        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)
        
        #### fetch data
    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open Csv",filetypes=(("CSV File",".csv"),("ALl File",".*")))
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)    
    ## export csv
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No Data Found to export")
                return False
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open Csv",filetypes=(("CSV File",".csv"),("ALl File",".*")))
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to "+os.path.basename(fln)+" successfully")    
        except Exception as es:
            messagebox.showerror("Error",f"Due To :{str(es)}")        
    
    ##get cursor 
    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content["values"]
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_department.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])

    #reset function
    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_department.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")
    
        
if __name__ == "__main__":
    root = tk.Tk()
    obj = Attendance(root)
    root.mainloop()        
    