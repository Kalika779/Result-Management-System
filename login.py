from tkinter import *
from PIL import Image,ImageTk,ImageDraw
from datetime import *
import time
from math import *
# import pymysql
import sqlite3
from create_db import DB_PATH
from tkinter import messagebox
import os

class Login_window:
    def __init__(self,root):
        self.root=root
        self.root.title("GUI Analog CLock")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#021e2f")

        #==================Background Color========================
        left_lbl=Label(self.root,bg="#08A3D2",bd=0)
        left_lbl.place(x=0,y=0,relheight=1,width=600)
        right_lbl=Label(self.root,bg="#031F3C",bd=0)
        right_lbl.place(x=600,y=0,relheight=1,relwidth=1)

        #=================== Frames=====================
        login_frame=Frame(self.root,bg="white")
        login_frame.place(x=250,y=100,width=800,height=500)
        title=Label(login_frame,text="LOGIN HERE",font=("times new Roman",30,"bold"),bg="white",fg="#08A3D2").place(x=250,y=50)
        email=Label(login_frame,text="Email Address",font=("times new Roman",18,"bold"),bg="white",fg="gray").place(x=250,y=150)
        self.txt_email=Entry(login_frame,font=("times new Roman",15),bg="lightgray",fg="gray")
        self.txt_email.place(x=250,y=180,width=350,height=35)
        password=Label(login_frame,text="Password",font=("times new Roman",18,"bold"),bg="white",fg="gray").place(x=250,y=250)
        self.txt_password=Entry(login_frame,font=("times new Roman",15),bg="lightgray",fg="gray")
        self.txt_password.place(x=250,y=280,width=350,height=35)

        btn_reg=Button(login_frame,text="Register new account?",font=("times new roman",15),bg="white",bd=0,fg="#B00857",cursor="hand2",command=self.register).place(x=250,y=320)
        btn_login=Button(login_frame,text="Login",font=("times new roman",20,"bold"),fg="white",bg="#B00857",cursor="hand2",command=self.login).place(x=250,y=380,width=180,height=40)


        #================= CLock======================
        # title=Label(self.root,text="ANALOG CLOCK",font=("times new roman",50,"bold"),bg="#04444a",fg="white").place(x=0,y=50,relwidth=1)
        self.lbl=Label(self.root,bg="#081923",bd=0)
        self.lbl.place(x=90,y=120,height=450,width=350)
        # self.clock_image()
        self.working()

    def register(self):
        self.root.destroy()
        import register_window
          
    def login(self):
            if self.txt_email.get()=="" or self.txt_password.get()=="":
                messagebox.showerror("Error","All fields are required !",parent=self.root)
            else:
                try:
                    con=sqlite3.connect(DB_PATH)
                    cur=con.cursor()
                    cur.execute("select * from employee2 where email=? and password=?",(self.txt_email.get(),self.txt_password.get(),))
                    row=cur.fetchone()
                    if row==None:
                        messagebox.showerror("Error","Email or Password is invalid",parent=self.root)
                        
                    else:
                        messagebox.showinfo("Success","Welcome to RMS",parent=self.root)
                        self.root.destroy()
                        os.system("python dashboard.py")
                    con.close()
                      
                except Exception as ex:
                      messagebox.showerror("Error",f"Error Due to {str(ex)}",parent=self.root)
                         
            
                  
           

    
    # def clock_image(self,hr,min_,sec_):
    #     clock = Image.new("RGB",(400,400),(255,255,255))
    #     draw=ImageDraw.Draw(clock)
    #     bg=Image.open("images/cl.jpg")
    #     bg=bg.resize((300,300),Image.Resampling.LANCZOS)
    #     clock.paste(bg,(50,50))
    #     # clock.save("images/images/clock_new.png")
    #     origin=200,200

    #     draw.line((origin,200+50*sin(radians(hr)),200-50*cos(radians(hr))),fill="black",width=4)
    #     draw.line((origin,200+80*sin(radians(min_)),200-80*cos(radians(min_))),fill="blue",width=3)
    #     draw.line((origin,200+100*sin(radians(sec_)),200-100*cos(radians(sec_))),fill="green",width=4)
    #     draw.ellipse((195,195,210,210),fill="black")
    #     clock.save("images/clock_new.png")
    def clock_image(self, hr, min_, sec_):
                clock = Image.new("RGB", (400,400), (8,25,25))
                draw = ImageDraw.Draw(clock)

                bg = Image.open("images/c.png")
                bg = bg.resize((300,300), Image.Resampling.LANCZOS)
                clock.paste(bg, (50,50))

                cx, cy = 200, 200

                draw.line((cx, cy,
               cx + 50*sin(radians(hr)),
               cy - 50*cos(radians(hr))),
               fill="black", width=4)

                draw.line((cx, cy,
               cx + 80*sin(radians(min_)),
               cy - 80*cos(radians(min_))),
               fill="blue", width=3)

                draw.line((cx, cy,
               cx + 100*sin(radians(sec_)),
               cy - 100*cos(radians(sec_))),
               fill="green", width=4)

                draw.ellipse((195,195,205,205), fill="black")
                clock.save("images/clock_new.png")

    # def working(self):
    #     h=datetime.now().time().hour
    #     m=datetime.now().time().minute
    #     s=datetime.now().time().second
    #     # print(h,m,s)
    #     hr=(h/24)*360
    #     min_=(m/60)*360
    #     sec_=(s/60)*360
    #     self.clock_image(hr,min_,sec_)
    #     self.img=ImageTk.PhotoImage(file="images/images/clock_new.png")
    #     self.lbl.config(image=self.img)
    #     self.lbl.after(200,self.working)
    def working(self):
            now = datetime.now()
            h = now.hour
            m = now.minute
            s = now.second

            hr = (h % 12) * 30 + (m / 60) * 30
            min_ = (m / 60) * 360 + (s / 60) * 6
            sec_ = (s / 60) * 360

            self.clock_image(hr, min_, sec_)
            self.img = ImageTk.PhotoImage(file="images/clock_new.png")
            self.lbl.config(image=self.img)
            self.lbl.after(200, self.working)

root=Tk()
obj=Login_window(root)
root.mainloop()