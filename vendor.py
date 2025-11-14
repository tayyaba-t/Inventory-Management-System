from tkinter import*
from tkinter import ttk,messagebox
#from PIL import Image,ImageTk
import sqlite3
class vendorClass:
  def __init__(self,root):
    self.root=root
    self.root.geometry('1100x500+220+130')
    self.root.title('Inventory Management System')
    self.root.config(bg="#FFD580")
    self.root.focus_force()
    #=======================================
    #all variables============
    self.var_searchby=StringVar()
    self.var_searchtxt=StringVar()


    self.var_vendor_invoice=StringVar()
    self.var_name=StringVar()
    self.var_contact=StringVar()


    #=====searchframe=======
   
    #=====options=====
    lbl_search=Label(self.root, text='Search by invoiceNo.',bg='#FFD580',font=('Copperplate Gothic Bold',13 ))
    lbl_search.place(x=430,y=380,height=35)
    


    txt_search=Entry(self.root, textvariable=self.var_searchtxt,font=('goudy old style',15),bg='lightyellow').place(x=640,y=380)
    btn_search=Button(self.root,text="Search",command=self.search,font=('goudy old style',15),bg='#87CEEB',fg="black",cursor="hand2").place(x=850,y=380,width=150,height=30)

    #===title====
    title=Label(self.root,text="Vendor details",font=('Castellar',20,'bold'),bg='#87CEEB',fg="black").place(x=0,y=10,relwidth=1,height=40)



    #==================content============
    #==========row1=========
    lbl_vendor_invoice=Label(self.root,text="Invoice no:",font=('goudy old style',18),bg='#FFD580',fg='black').place(x=500,y=150)
    
    txt_vendor_invoice=Entry(self.root,textvariable=self.var_vendor_invoice,font=('goudy old style',15),bg='lightyellow').place(x=640,y=150)
    
    #=========row2========
    lbl_name=Label(self.root,text="Name:",font=('goudy old style',18),bg='#FFD580').place(x=500,y=180)
    txt_name=Entry(self.root,textvariable=self.var_name ,font=('goudy old style',15),bg='lightyellow').place(x=640,y=180)
    
    #========row3========
    lbl_contact=Label(self.root,text="Contact:",font=('goudy old style',18),bg='#FFD580').place(x=500,y=210)
    txt_contact=Entry(self.root,textvariable=self.var_contact ,font=('goudy old style',15),bg='lightyellow').place(x=640,y=210)
    
    #============row4=======
    lbl_desc=Label(self.root,text="Description:",font=('goudy old style',18),bg='#FFD580').place(x=500,y=240)
    #txt_desc=Entry(self.root,textvariable=self.var_description,font=('goudy old style',15),bg='#FFD580').place(x=150,y=230,width=180)
    self.txt_desc=Text(self.root,font=('goudy old style',15),bg="lightyellow")
    self.txt_desc.place(x=640,y=240,width=400,height=80)
   #======================buttons============
    btn_add=Button(self.root,text="Save",command=self.add,font=('goudy old style',15),bg='#ffee93',fg="black",cursor='hand2').place(x=500,y=80,width=110,height=35)
    btn_update=Button(self.root,text="Update",command=self.update,font=('goudy old style',15),bg='#90EE90',fg="black",cursor='hand2').place(x=620,y=80,width=110,height=35)
    lbl_delete=Button(self.root,text="Delete",command=self.delete,font=('goudy old style',15),bg='#29b6f6',fg="black",cursor='hand2').place(x=740,y=80,width=110,height=35)
    lbl_clear=Button(self.root,text="Clear",command=self.clear,font=('goudy old style',15),bg='#D3D3D3',fg="black",cursor='hand2').place(x=860,y=80,width=110,height=35)
    

    #===========emp details
    emp_frame=Frame(self.root,bd=3,relief=RIDGE)
    emp_frame.place(x=10,y=80,width=400,height=350)

    scrolly=Scrollbar(emp_frame,orient=VERTICAL)
    scrollx=Scrollbar(emp_frame,orient=HORIZONTAL)


    self.VendorTable=ttk.Treeview(emp_frame,columns=('invoice','name','contact','desc'),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
    scrollx.pack(side=BOTTOM,fill=X)
    scrolly.pack(side=RIGHT,fill=Y)
    scrollx.config(command=self.VendorTable.xview)
    scrolly.config(command=self.VendorTable.yview)

    self.VendorTable.heading('invoice',text='invoice')
    self.VendorTable.heading('name',text='Name')
    self.VendorTable.heading('contact',text='Contact')
    self.VendorTable.heading('desc',text='Desc')
    self.VendorTable['show']='headings'


    self.VendorTable.column("invoice",width=90)
    self.VendorTable.column("name",width=100)
    self.VendorTable.column("contact",width=100)
    self.VendorTable.column("desc",width=100)
    self.VendorTable.pack(fill=BOTH,expand=1)
    self.VendorTable.bind("<ButtonRelease-1>",self.get_data)

    self.show( )
  #======================================================================================================================
  def add(self):
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    try:
      if self.var_vendor_invoice.get()=="":
        messagebox.showerror("Error","Invoice number must be added",parent=self.root)
      else:
          cur.execute('Select * from Vendor where invoice=?',(self.var_vendor_invoice.get(),))
          row=cur.fetchone()
          if row!=None:
            messagebox.showerror("Error","this number already assigned, try different",parent=self.root)
          else:
            cur.execute("insert into vendor(invoice,name,contact,desc) values(?,?,?,?)",(
                          self.var_vendor_invoice.get(),
                          self.var_name.get(),
                          self.var_contact.get(),
                          self.txt_desc.get('1.0',END),
                          
    ))
          con.commit() 
          messagebox.showinfo("Success","Vendor Added Successfully",parent=self.root)
          self.show()
    except Exception as ex:
        messagebox.showerror("error ",f"Error due to : {str(ex)}")
  def show(self):
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    try:
      cur.execute('Select * from Vendor')
      rows=cur.fetchall()
      self.VendorTable.delete(*self.VendorTable.get_children())
      for row in rows:
        self.VendorTable.insert('',END,values=row)
    except Exception as ex:
      messagebox.showerror("Errorshow",f"Error due to : {str(ex)}",parent=self.root)


  def get_data(self,ev):
    f=self.VendorTable.focus()
    content=(self.VendorTable.item(f))
    row=content['values']
    #print(row)
    self.var_vendor_invoice.set(row[0])
    self.var_name.set(row[1])
    self.var_contact.set(row[2])
    self.txt_desc.delete('1.0',END)
    self.txt_desc.insert(END,row[3])
        
  def update(self):
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    try:
      if self.var_vendor_invoice.get()=="":
          messagebox.showerror("Error","Invoice number must be added",parent=self.root)
      else:
          cur.execute('Select * from Vendor where invoice=?',(self.var_vendor_invoice.get(),))
          row=cur.fetchone()
          if row==None:
            messagebox.showerror("Error","invalid number",parent=self.root)
          else:
              cur.execute("update Vendor set name=?,contact=? desc=? where invoice=? ",(
                              self.var_name.get(),
                              self.var_contact.get(),
                              self.txt_desc.get('1.0',END),
                              self.var_vendor_invoice.get(),
                              
        ))
          con.commit() 
          messagebox.showinfo("Success","Vendor updated Successfully",parent=self.root)
          self.show()
    except Exception as ex:
        messagebox.showerror("errorup ",f"Error due to : {str(ex)}")
  def delete(self):
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    try:
      if self.var_vendor_invoice.get()=="":
          messagebox.showerror("Error","Invoice number must be added",parent=self.root)
      else:
          cur.execute('Select * from Vendor where invoice=?',(self.var_vendor_invoice.get(),))
          row=cur.fetchone()
          if row==None:
            messagebox.showerror("Error","invalid number",parent=self.root)
          else:
              cur.execute('delete from Vendor where invoice=?',(self.var_vendor_invoice.get(),))
              con.commit()
              messagebox.showinfo("Delete","Vendor deleted successfully",parent=self.root)
              self.clear()

    
    except Exception as ex:
      messagebox.showerror("errordel ",f"Error due to : {str(ex)}")

  def clear(self):
    self.var_vendor_invoice.set("")
    self.var_name.set("")
    self.var_contact.set("")
    self.txt_desc.delete('1.0',END)
    self.var_searchtxt.set("")
    self.show()


  def search(self):
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    try:
      if self.var_searchtxt.get()=="":
        messagebox.showerror("error",'invoice number input should be required',parent=self.root)
      else:
        cur.execute('Select * from Vendor where invoice=?',(self.var_searchtxt.get(),)) #query for search
        row=cur.fetchone()
        if row!=None:
          self.VendorTable.delete(*self.VendorTable.get_children())
          self.VendorTable.insert('',END,values=row)
        else:
          messagebox.showerror("error",'no record found',parent=self.root)
      

    except Exception as ex:
      messagebox.showerror("Errorsearch",f"Error due to : {str(ex)}",parent=self.root)







if __name__=="__main__":
  root=Tk()
  obj=vendorClass(root)
  root.mainloop()