import sqlite3
from tkinter import*
#from PIL import Image,ImageTk
from vendor import vendorClass
from product import productClass
from sales import salesClass
from billing import BillClass
from tkinter import messagebox
import time
class IMS:
  def __init__(self,root):
    self.root=root
    self.root.geometry("1100x500+220+130")#'1350x700+0+0')
    self.root.title('Inventory Management System')
    self.root.config(bg="#FFD580")
    #=====title====
    self.icon_title=PhotoImage( file='logoo.png')
    title=Label(self.root,text='Big Buy Mart',font=('Arial', 40,'bold'),bg='#FFFFE0',fg='orange').place(x=0,y=0,relwidth=1,height=70)
    #image=self.icon_title.compound=RIGHT
    btn_logout=Button(self.root,text='logout',font=('Arial',16,'bold'),bg='grey',fg='white',cursor='hand2').place(x=800,y=10,height=30,width=150)
    #=====clock=====
    self.label_clock=Label(self.root,text='Inventory Management System\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS', font=('Arial', 15,),bg='orange',fg='white')
    self.label_clock.place(x=0,y=70,relwidth=1,height=30)


    #=====right menu=====

    RightMenu=Frame(self.root,bd=2,relief=RIDGE)
    RightMenu.place(x=800,y=102,width=200,height=400)
    # self.MenuLogo=Image.open("logoo.png")
    # self.MenuLogo=self.MenuLogo.resize(200,200),Image.ANTIALIAS
    # self.MenuLogo=ImageTK.PhotoImage(self.MenuLogo)
    #self.icon_side=PhotoImage( file='images/side.png')
    lbl_menu=Label(RightMenu,text='Menu',pady=20,font=('Times new roman',20,'bold'),bg='#FFFFE0').pack(side=TOP,fill=X)


    btn_product=Button(RightMenu,text='Products',command=self.product,compound=LEFT,pady=20,anchor='w',font=('Arial',15,'bold'),bg='#FFFFE0',bd=3,cursor='hand2').pack(side=TOP,fill=X)
    btn_vendor=Button(RightMenu,text='vendor ',command=self.vendor,compound=LEFT,padx=5,pady=20,anchor='w',font=('Arial',15,'bold'),bg='#FFFFE0',bd=3,cursor='hand2').pack(side=TOP,fill=X)
    btn_sales=Button(RightMenu,text='sales and billing',compound=LEFT,padx=5,pady=20,anchor='w',font=('Arial',15,'bold'),bg='#FFFFE0',bd=3,cursor='hand2').pack(side=TOP,fill=X)
    btn_exit=Button(RightMenu,text='Exit',compound=LEFT,padx=5,pady=20,anchor='w',font=('Arial',15,'bold'),bg='#FFFFE0',bd=3,cursor='hand2').pack(side=TOP,fill=X)
    
    # lbl_Logo=Label(RightMenu,image=self.MenuLogo)
    # lbl_Logo.pack(side=TOP,fill=X)
    # self.logo=Image.open('images/logoo.png')
    # self.logo=self.logo.resize((200,200),Image.ANTIALIAS)

    
    #btn_=Button(RightMenu,text='Products',image=self.icon_side,compound=LEFT,padx=20,font=('Arial',20,'bold'),bg='#FFFFE0',bd=3,cursor='hand2').pack(side=TOP,fill=X)


      #====content====
    self.lbl_inventory=Label(self.root,text='view total inventory\n',bg='#ffb347',fg='black',font=('Arial' ,20,'bold '))
    self.lbl_inventory.place(x=370,y=120,height=150,width=300)

    self.lbl_sales=Label(self.root,text='view total sales\n [ 0 ]',bg='#91DDF2',fg='black',font=('Arial' ,20,'bold '))
    self.lbl_sales.place(x=370,y=300,height=150,width=300)

    self.lbl_venndor=Label(self.root,text='Total vendors\n [ 0 ]',bg='#FF6961',fg='black',font=('Arial' ,20,'bold '))
    self.lbl_venndor.place(x=10,y=120,height=150,width=300)

    self.lbl_stock=Label(self.root,text='view stock report\n [ 0 ]',bg='#a1c89e',fg='black',font=('Arial' ,20,'bold '))
    self.lbl_stock.place(x=10,y=300,height=150,width=300)

      #=====footer=====
    
    label_footer=Label(self.root,text='Inventory Management System of Big Buy Mart', font=('Arial', 15,),bg='orange',fg='white').pack(side=BOTTOM,fill=X)
    
    self.update_content()
  def update_content(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute('select * from product')
            product=cur.fetchall()
            self.lbl_inventory.config(text=f' total inventory\n[ {str(len(product))}]')

            cur.execute('select * from vendor')
            vendor=cur.fetchall()
            self.lbl_venndor.config(text=f'Total vendors\n[ {str(len(vendor))}]')
            
            #bill=len(os.listdir('bill))
            #self.lbl_sales.config(text=f'Total sales [{str(bill)}]')
            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")
            self.label_clock.config(text=f"Welcome to Inventory Management System\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
            self.label_clock.after(200, self.update_content)
        
        except Exception as ex:
            messagebox.showerror("error ",f"Error due to : {str(ex)}")
  
  #==========================================
  def vendor(self):
    self.new_win=Toplevel(self.root)
    self.new_obj=vendorClass(self.new_win)
  def product(self):
    self.new_win=Toplevel(self.root)
    self.new_obj=productClass(self.new_win)
  def sales(self):
    self.new_win=Toplevel(self.root)
    self.new_obj=salesClass(self.new_win)
  def billing(self):
    self.new_win=Toplevel(self.root)
    self.new_obj=BillClass(self.new_win)

if __name__=="__main__":
  root=Tk()
  obj=IMS(root)
  root.mainloop()
# 