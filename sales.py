from tkinter import*
from tkinter import ttk, messagebox
import sqlite3
import os
class salesClass:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System")
        self.root.config(bg="white")
        self.root.focus_force()
        
        self.bill_list=[]
        self.var_invoice=StringVar()

        # ===title====
        lbl_title = Label(self.root, text="View Customer Bill", font=("goudy old style", 18), bg="#0f4d7d",fg="white").pack(side=TOP, fill=X)
        lbl_invoice = Label(self.root, text="Invoice No.", font=("goudy old style", 15), bg="white",fg="black").place(x=50,y=100)
        txt_invoice = Entry(self.root, textvariable=self.var_invoice, font=("goudy old style", 15), bg="white", fg="black").place(x=160, y=100, width=180,height=28)
        
        btn_search = Button(self.root, text="Search",command=self.search, font=("goudy old style", 15,'bold'),bg="#2196f3", fg="white", cursor="hand2").place(x=360, y=100, width=120, height=28)
        btn_clear = Button(self.root, text="clear",command=self.clear, font=("goudy old style", 15, 'bold'),bg="#d4867f", cursor="hand2").place(x=500, y=100, width=120, height=28)

        # ==Sales Frame==
        salesFrame = Frame(self.root, bd=3, relief=RIDGE)
        salesFrame.place(x=50, y=140, width=200, height=330)

        scrolly = Scrollbar(salesFrame, orient=VERTICAL)
        self.sales_List=Listbox(salesFrame,font=("goudy old style",15),bg="white",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.sales_List.yview)
        self.sales_List.pack(fill=BOTH,expand=1)
        self.sales_List.bind("<ButtonRelease-1>",self.get_data)

        #===Bills Area===
        billFrame = Frame(self.root, bd=3, relief=RIDGE)
        billFrame.place(x=280, y=140, width=410, height=330)
        
        
        lbl_title2 = Label(billFrame, text="View Customer Bill", font=("goudy old style", 20), bg="lightcyan").pack(side=TOP, fill=X)
        
        scrolly2 = Scrollbar(billFrame, orient=VERTICAL)
        self.bill_area = Text(billFrame,  bg="tan", yscrollcommand=scrolly.set)
        scrolly2.pack(side=RIGHT, fill=Y)
        scrolly2.config(command=self.bill_area.yview)
        self.bill_area.pack(fill=BOTH, expand=1)
        
        self.show()
        #===
    def show(self):
        del self.bill_list[:]
        self.sales_List.delete(0,END)
        #print(os.listdir('../IMS'))  bill.txt
        for i in os.listdir("bill"):
            if i.split('.')[-1]=="txt":
                self.sales_List.insert(END,i)
                self.bill_list.append(i.split('.')[0])
    def get_data(self,ev):
        index_=self.sales_List.curselection()
        file_name=self.sales_List.get(index_)
        print(file_name)
        fp=open(f'bill/{file_name}','r')
        for i in fp:
            self.bill_area.insert(END,i)
        fp.close()

    def search(self):
        if self.var_invoice.get()=="":
            messagebox.showerror("Error","Invoice no. should be required", parent=self.root)
        else:
            if self.var_invoice.get() in self.bill_list:
                #print("Yes find invoice")
                fp=open(f'bill/{self.var_invoice.get()}.txt','r')
                self.bill_area.delete("1.0",END)
                for i in fp:
                    self.bill_area.insert(END,i)
                fp.close()
            else:
                messagebox.showerror("Error","Invalid Invoice no.", parent=self.root)

    def clear(self):
        self.show()
        self.bill_area.delete("1.0",END)

if __name__ == "__main__":
    root = Tk()
    obj = salesClass(root)
    root.mainloop()
