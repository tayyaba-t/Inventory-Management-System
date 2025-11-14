from tkinter import *
#from PIL import Image, ImageT #pip install pillow
from tkinter import ttk, messagebox
import sqlite3
import time


class BillClass:
    lbl_clock: object

    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Management System")
        self.root.config(bg="white")
        self.cart_list = []
        self.var_searchby=StringVar()
        self.var_search=StringVar()
        # ===title===
        # self.icon_title=PhotoImage(file="IMS.png")
        title = Label(self.root, text="Inventory Management System", font=("times new roman", 48, "bold"), bg="#151c42",
                      fg="white", anchor="w", padx=20).place(x=0, y=0, relwidth=1, height=70)

        # ===btn_logout===
        btn_logout = Button(self.root, text="Logout", font=("times new roman", 15, "bold"), bg="teal",
                            cursor="hand2").place(x=1150, y=10, height=50, width=150)
        # ===clock===
        self.lbl_clock = Label(self.root,
                               text="Welcome to Inventory Management System\t\t Date: DD-MM-YYYY\t\t Time:HH:MM:SS",
                               font=("times new roman", 15), bg="#2f0148", fg="white")
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)
        # ===ProductFrame===
        

        ProductFrame1 = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        ProductFrame1.place(x=6, y=110, width=410, height=550)

        pTitle = Label(ProductFrame1, text="All Products", font=("Futura", 20, "bold"), bg="#808000", fg="white").pack(
            side=TOP, fill=X)

        # ===Product Search Frame====
        self.var_search = StringVar()
        ProductFrame2 = Frame(ProductFrame1, bd=2, relief=RIDGE, bg="white")
        ProductFrame2.place(x=2, y=42, width=398, height=90)

        lbl_search = Label(ProductFrame2, text="Search Product  |  ByName", font=("times new roman", 15, "bold"),
                           bg="white", fg="black").place(x=2, y=5)
        lbl_search = Label(ProductFrame2, text="Product Name", font=("times new roman", 15, "bold"), bg="white").place(
            x=2, y=45)
        txt_search = Entry(ProductFrame2, textvariable=self.var_search, font=("times new roman", 15,),
                           bg="#d79aed").place(x=128, y=47, width=150, height=22)
        btn_search = Button(ProductFrame2, text="Search", command=self.search, font=("goudy old style", 15),
                            bg="#2196f3", fg="white", cursor="hand2").place(x=280, y=47, width=100, height=22)
        btn_show_all = Button(ProductFrame2, text="Show All", command=self.show, font=("goudy old style", 15),
                              bg="#d4867f", fg="white", cursor="hand2").place(x=240, y=10, width=100, height=22)

        # ==Product Detail Frame==
        ProductFrame3 = Frame(ProductFrame1, bd=3, relief=RIDGE)
        ProductFrame3.place(x=2, y=140, width=398, height=380)

        scrolly = Scrollbar(ProductFrame3, orient=VERTICAL)
        scrollx = Scrollbar(ProductFrame3, orient=HORIZONTAL)

        self.product_table = ttk.Treeview(ProductFrame3, columns=("pid", "name", "price", "qty", "status"),
                                          yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)
        self.product_table.heading("pid", text=" PID")
        self.product_table.heading("name", text="Name")
        self.product_table.heading("price", text="Price")
        self.product_table.heading("qty", text="QTY")
        self.product_table.heading("status", text="Status")
        self.product_table["show"] = "headings"
        self.product_table.column("pid", width=50)
        self.product_table.column("name", width=100)
        self.product_table.column("price", width=100)
        self.product_table.column("qty", width=40)
        self.product_table.column("status", width=90)
        self.product_table.pack(fill=BOTH, expand=1)
        self.product_table.bind("<ButtonRelease-1>",self.get_data)
       


        Ibl_note = Label(ProductFrame1, text="Note:Enter 0 quantity to remove product from the cart",
                         font=("time new roman", 12), anchor="w", bg="white", fg="red").pack(side=BOTTOM, fill=X)

        # ===Customer Frame===
        self.var_cname = StringVar()
        self.var_contact = StringVar()
        CustomerFrame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        CustomerFrame.place(x=420, y=110, width=530, height=70)
        etitle = Label(CustomerFrame, text="Customer Details", font=("time new roman", 15), bg="olive").pack(side=TOP,
                                                                                                             fill=X)
        lbl_name = Label(CustomerFrame, text="Name", font=("time new roman", 15), bg="white", fg="red").place(x=5, y=35)
        txt_name = Entry(CustomerFrame, textvariable=self.var_cname, font=("time new roman", 13),
                         bg="lightyellow").place(x=80, y=35, width=180)
        lbl_contact = Label(CustomerFrame, text="Conatct No.", font=("time new roman", 15), bg="white", fg="red").place(
            x=270, y=35)
        txt_contact = Entry(CustomerFrame, textvariable=self.var_contact, font=("time new roman", 13),
                            bg="lightyellow").place(x=380, y=35, width=140)

        # ===Cal Cart button===

        Cal_CartFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Cal_CartFrame.place(x=420, y=190, width=530, height=360)

        # ===Calculator Frame===

        self.var_cal_input = StringVar()

        Cal_Frame = Frame(Cal_CartFrame, bd=9, relief=RIDGE, bg="white")
        Cal_Frame.place(x=5, y=10, width=268, height=340)

        self.txt_cal_input = Entry(Cal_Frame, textvariable=self.var_cal_input, font=("arial", 15, "bold"), width=21,
                                   bd=10, relief=GROOVE, state="readonly", justify=RIGHT)
        self.txt_cal_input.grid(row=0, columnspan=4)

        btn_7 = Button(Cal_Frame, text='7', font=("times new roman", 15, "bold"), command=lambda: self.get_input(7),
                       bd=5, width=4, pady=10, cursor='hand2').grid(row=1, column=0)
        btn_8 = Button(Cal_Frame, text='8', font=("times new roman", 15, "bold"), command=lambda: self.get_input(8),
                       bd=5, width=4, pady=10, cursor='hand2').grid(row=1, column=1)
        btn_9 = Button(Cal_Frame, text='9', font=("times new roman", 15, "bold"), command=lambda: self.get_input(9),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=1, column=2)
        btn_sum = Button(Cal_Frame, text='+', font=("times new roman", 15, "bold"), command=lambda: self.get_input("+"),
                         bd=5, width=4, pady=10, cursor="hand2").grid(row=1, column=3)

        btn_4 = Button(Cal_Frame, text='4', font=("times new roman", 15, "bold"), command=lambda: self.get_input(4),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=2, column=0)
        btn_5 = Button(Cal_Frame, text='5', font=("times new roman", 15, "bold"), command=lambda: self.get_input(5),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=2, column=1)
        btn_6 = Button(Cal_Frame, text='6', font=("times new roman", 15, "bold"), command=lambda: self.get_input(6),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=2, column=2)
        btn_sub = Button(Cal_Frame, text="-", font=("times new roman", 15, "bold"), command=lambda: self.get_input('-'),
                         bd=5, width=4, pady=10, cursor="hand2").grid(row=2, column=3)

        btn_1 = Button(Cal_Frame, text='1', font=("times new roman", 15, "bold"), command=lambda: self.get_input(1),
                       bd=5, width=4, pady=10, cursor=" hand2").grid(row=3, column=0)
        btn_2 = Button(Cal_Frame, text='2', font=("times new roman", 15, "bold"), command=lambda: self.get_input(2),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=3, column=1)
        btn_3 = Button(Cal_Frame, text='3', font=("times new roman", 15, "bold"), command=lambda: self.get_input(3),
                       bd=5, width=4, pady=10, cursor="hand2").grid(row=3, column=2)
        btn_mul = Button(Cal_Frame, text="*", font=("times new roman", 15, "bold"), command=lambda: self.get_input("*"),
                         bd=5, width=4, pady=10, cursor="hand2").grid(row=3, column=3)

        btn_0 = Button(Cal_Frame, text='0', font=("times new roman", 15, "bold"), command=lambda: self.get_input(0),
                       bd=5, width=4, pady=15, cursor="hand2").grid(row=4, column=0)
        btn_c = Button(Cal_Frame, text='c', font=("times new roman", 15, "bold"), command=self.clear_cal, bd=5, width=4,
                       pady=15, cursor="hand2").grid(row=4, column=1)
        btn_eq = Button(Cal_Frame, text='=', font=("times new roman", 15, "bold"), command=self.perform_cal, bd=5,
                        width=4, pady=15, cursor="hand2").grid(row=4, column=2)
        btn_div = Button(Cal_Frame, text="/", font=("times new roman", 15, "bold"), command=lambda: self.get_input("/"),
                         bd=5, width=4, pady=15, cursor="hand2").grid(row=4, column=3)
        # ==Cart Frame==
        cart_Frame = Frame(Cal_CartFrame, bd=3, relief=RIDGE)
        cart_Frame.place(x=280, y=8, width=245, height=342)
        self.cartTitle = Label(cart_Frame, text="Cart Totalproduct: [0]", font=("time new roman", 15), bg="lightgray")
        self.cartTitle.pack(side=TOP, fill=X)

        scrolly = Scrollbar(cart_Frame, orient=VERTICAL)
        scrollx = Scrollbar(cart_Frame, orient=HORIZONTAL)

        self.carttable = ttk.Treeview(cart_Frame, columns=("pid", "name", "price", "qty"), yscrollcommand=scrolly.set,
                                      xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.carttable.xview)
        scrolly.config(command=self.carttable.yview)
        self.carttable.heading("pid", text=" PID")
        self.carttable.heading("name", text="Name")
        self.carttable.heading("price", text="Price")
        self.carttable.heading("qty", text="QTY")
        self.carttable["show"] = "headings"
        self.carttable.column("pid", width=40)
        self.carttable.column("name", width=90)
        self.carttable.column("price", width=90)
        self.carttable.column("qty", width=40)
        self.carttable.pack(fill=BOTH, expand=1)
        self.carttable.bind("<ButtonRelease-1>", self.get_data_cart)

        # ===ADD CART FRAME===
        self.var_pid = StringVar()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_stock = StringVar()

        Add_CartwidgetsFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Add_CartwidgetsFrame.place(x=420, y=550, width=530, height=110)

        Ibl_p_name = Label(Add_CartwidgetsFrame, text="Product Name", font=("time new roman", 15), bg="white").place(
            x=5, y=5)
        txt_p_name = Entry(Add_CartwidgetsFrame,textvariable=self.var_name ,font=("time new roman", 15),bg="lightyellow",state="readonly").place(x=5, y=35, width=190, height=22)

        Ibl_p_price = Label(Add_CartwidgetsFrame, text="Price Per Qty", font=("time new roman", 15), bg="white").place(
            x=230, y=5)
        txt_p_price = Entry(Add_CartwidgetsFrame,textvariable=self.var_price,font=("time new roman", 15),
                            bg="lightyellow",state="readonly").place(x=230, y=35, width=140, height=22)

        Ibl_p_qty = Label(Add_CartwidgetsFrame, text="Quantity", font=("time new roman", 15), bg="white").place(x=400,
                                                                                                                y=5)
        txt_p_qty = Entry(Add_CartwidgetsFrame,textvariable=self.var_qty,font=("time new roman", 15),
                          bg="lightcyan").place(x=400, y=35, width=120, height=22)

        self.lbl_inStock =Label(Add_CartwidgetsFrame, text="In Stock", font=("time new roman", 15), bg="white")
        self.lbl_inStock.place(x=5, y=70)

        btn_clear_cart = Button(Add_CartwidgetsFrame, text="Clear", command=self.clear_cart,
                                font=("time new roman", 15), bg="violet", cursor="hand2").place(x=180, y=70, width=150,
                                                                                                height=30)
        btn_add_cart = Button(Add_CartwidgetsFrame, text="Add | Update", command=self.add_update_cart,
                              font=("time new roman", 15), bg="violet", cursor="hand2").place(x=340, y=70, width=180,
                                                                                              height=30)

        # ===billing===

        billFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        billFrame.place(x=953, y=110, width=340, height=380)
        
        BTitle = Label(billFrame, text="Customer Bill Area", font=("time new roman", 20, "bold"), bg="olive",
                       fg="white").pack(side=TOP, fill=X)
        scrolly = Scrollbar(billFrame, orient=VERTICAL)
        scrolly.pack(side=RIGHT, fill=Y)
        self.txt_bill_area = Text(billFrame, yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH, expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

        # ===billing buttons===
        billMenuFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        billMenuFrame.place(x=953, y=492, width=390, height=140)
        self.lbl_amnt = Label(billMenuFrame, text="Bill Amount\n[0]", font=("time new roman", 14, "bold"), bg="#dea2a2",
                              fg="white")
        self.lbl_amnt.place(x=2, y=5, width=105, height=70)
        self.lbl_discount = Label(billMenuFrame, text="Discount\n[5%]", font=("time new roman", 15, "bold"),
                                  bg="#dea2a2", fg="white")
        self.lbl_discount.place(x=110, y=5, width=101, height=70)
        self.lbl_netpay = Label(billMenuFrame, text="Net Pay\n[0]", font=("time new roman", 15, "bold"), bg="#dea2a2",
                                fg="white")
        self.lbl_netpay.place(x=214, y=5, width=101, height=70)

        btn_print = Button(billMenuFrame, text="Print", cursor="hand2", font=("time new roman", 15, "bold"),
                           bg="#68558a", fg="white")
        btn_print.place(x=2, y=80, width=100, height=50)

        btn_clear_all = Button(billMenuFrame, text="Clear All", command=self.clear_all, cursor="hand2",
                               font=("time new roman", 15, "bold"), bg="#68558a", fg="white")
        btn_clear_all.place(x=105, y=80, width=105, height=50)

        btn_generate = Button(billMenuFrame, text="Generate/save \n Bill", command=self.generate_bill, cursor="hand2",
                              font=("time new roman", 8, "bold"), bg="#68558a", fg="white")
        btn_generate.place(x=215, y=80, width=120, height=50)
        
        self.show()
        # ===footer===

       # lbl_footer = Label(self.root, text="Inventory Management System\nfor any technical issue contact: +923XXXXX190",
                           #font=("times new roman", 12), bg="#2f0148", fg="white").pack(side=BOTTOM, fill=X)
        #self.show()
        # self.bill_top()
        #self.update_date_time()

        # ===All Function===
        # ===get function===

    def get_input(self, num):
        xnum = self.var_cal_input.get() + str(num)
        self.var_cal_input.set(xnum)

    def clear_cal(self):
        self.var_cal_input.set("")

    def perform_cal(self):
        result = self.var_cal_input.get()
        self.var_cal_input.set(eval(result))

        # ===Show function====

    def show(self):
        con = sqlite3.connect(database=r"ims.db")
        cur = con.cursor()
        try:
            cur.execute("select pid, name,qty,price,status  from product")
            rows = cur.fetchall()
            self.product_table.delete(*self.product_table.get_children())
            for row in rows:
                self.product_table.insert('',END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    # ===search function===
    def search(self):
        connection = sqlite3.connect(database=r"ims.db")
        cur = connection.cursor()

        try:
            if self.var_search.get() == "Select:":
                messagebox.showerror("Error", "Search input should be required", parent=self.root)
            else:
                cur.execute("select *from product where name LIKE '%" + self.var_search.get() + "%'")
                            #pid,name,price,qty,status from product where name LIKE '%'" + self.var_search.get() + '"%" and status="Active"')
                rows = cur.fetchall()
                if len(rows) != 0:
                    self.product_table.delete(*self.product_table.get_children())
                    for row in rows:
                        self.product_table.insert('',END, values=row)
                else:
                    messagebox.showerror("Error", "No record found!!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", "Error due to: {str(ex)}", parent=self.root)

    def get_data_cart(self,ev):
        f=self.carttable.focus()
        content = (self.carttable.item(f))
        row = content['values']
        self.var_pid.set(row[0])
        self.var_name.set(row(1))
        self.var_price.set(row[2])
        self.lbl_inStock.config(text=f"In Stock [{str(row[3])}]")
        self.var_stock.set(row[3])
        self.var_qty.set("1")

    def get_data(self,ev):
        f=self.product_table.focus()
        content = (self.product_table.item(f))
        row = content['values']
        self.var_pid.set(row[0])
        self.var_name.set(row(1))
        self.var_price.set(row[2])
        #self.var_qty.set(row[3])
        self.lbl_inStock.config(text=f"In Stock [{str(row[3])}]")
        #self.var_stock.set(row[4])

    def add_update_cart(self):
        if self.var_pid.get() == "":
            messagebox.showerror('Error', "Please select [product from the list", parent=self.root)
        elif self.var_qty.get() == "":
            messagebox.showerror('Error', "Quantity is Required", parent=self.root)
        # elif int(self.var_qty.get()) > int(self.var_stock.get()):
        #     messagebox.showerror('Error', "Invalid Quantity", parent=self.root)
        else:
            price_cal = int(self.var_qty.get()) * float(self.var_price.get())#
            price_cal = float(price_cal)#
            print(price_cal)
            #price_cal = self.var_price.get()
            # cart_data[self.var_pid.get(), self.var_name.get(), price_cal, self.var_qty.get(), self.var_stock.get()]

            # # ==Update Cart==
            # present = "no"
            # index_ = 0
            # for row in self.cart_list:
            #     if self.var_pid.get() == row[0]:
            #         present = "yes"
            #         break
            #     index_ += 1
            # if present == "yes":
            #     op = messagebox.askyesno("confirm","Product already present\nDo you want to update | Remove from the cart list",parent=self.root)
            #     if op == True:
            #         if self.var_qty.get() == "0":
            #             self.cart_list.pop(index_)
            #         else:
            #             # self.cart_list[index_][2] = price_cal
            #             self.cart_list[index_][3] = self.var_qty.get()
            # else:
            #     self.cart_list.append(cart_data)
            # self.show_cart()
            # self.bill_updates()

    def bill_updates(self):
        self.bill_amnt = 0
        self.net_pay = 0
        self.discount = 0
        for row in self.cart_list:
            self.bill_amnt = self.bill_amnt + (float(row[2]) * int(row[3]))
        self.discount = (self.bill_amnt * 5) / 100
        self.net_pay = self.bill_amnt - self.discount
        self.lbl_amnt.config(text=f"Bill Amnt.\n{str(self.bill_amnt)}")
        self.lbl_netpay.config(text=f"Net Pay\n{str(self.net_pay)}")
        self.cartTitle.config(text=f"Cart \t Total Product: [{str(len(self.cart_list))}]")

    def show_cart(self):
        try:
            self.carttable.delete(self.carttable.get_children())
            for row in self.cart_list:
                self.carttable.insert(END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def generate_bill(self):
        if self.var_cname.get() == "" or self.var_contact.get() == "":
            messagebox.showerror("Error", f"Customr Details are required", parent=self.root)
        elif len(self.cart_list) == 0:
            messagebox.showerror("Error", f"Please add product to the cart!!!", parent=self.root)
        else:
            # ====Bill Top===
            self.bill_top()
            # ====Bill Middle===
            self.bill_middle()
            # ====Bill Bottom===
            self.bill_bottom()

            fp = open(f"bill/{str(self.invoice)}.txt", "w")
            fp.write(self.txt_bill_area.get("1.0", END))
            fp.close()
            messagebox.showinfo("Saved", "Bill has been generated / saved in Backend", parent=self.root)

    def bill_top(self):
        self.invoice = int(time.strftime("%H%M%S")) + int(time.strftime("%d%m%Y"))
        bill_top_temp = f'''
\t\tBig Buy Mart-Inventory
\t Phone No. 9234********, Karachi-75300
{str("=" * 47)}
 Customer Name: {self.var_cname.get()}
 Ph no. :{self.var_contact.get()}
 Bill No. {str(self.invoice)}\t\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("=" * 47)}
 Product Name\t\t\tQTY\tPrice
{str("=" * 47)}       
        '''
        self.txt_bill_area.delete('1.0', END)
        self.txt_bill_area.insert('1.0', bill_top_temp)

    def bill_bottom(self):
        bill_bottom_temp = f'''
{str("=" * 47)}
Bill
Amount\t\t\t\tRs.{self.bill_amnt}
Discount\t\t\t\tRs.{self.discount}
Net Pay\t\t\t\tRs.{self.net_pay}
{str("=" * 47)}\n
        '''
        self.txt_bill_area.insert(END, bill_bottom_temp)

    def bill_middle(self):
        connection = sqlite3.connect(database=r"ims.db")
        cur = connection.cursor()
        try:
            for row in self.cart_list:
                # pid,name,price,qty,stock
                pid = row[0]
                name = row[1]
                qty = int(row[4]) - int(row[3])
                if int(row[3]) == int(row[4]):
                    status = "Inactive"
                if int(row[3]) != int(row[4]):
                    status = "Active"

                price = float(row[2]) * int(row[3])
                price = str(price)
                self.txt_bill_area.insert(END, "\n " + name + "\t\t\t" + row[3] + "\tRs." + price)
                # ===Update qty in product table===
                cur.execute("Update product set qty=?, status=? where pid=?", (
                    qty,
                    status,
                    pid
                ))
                con.commit()
            con.close()
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def clear_cart(self):
        self.var_pid.set('')
        self.var_name.set('')
        self.var_price.set('')
        self.var_qty.set('')
        self.lbl_inStock.config(text=f"In Stock")
        self.var_stock.set('')

    def clear_all(self):
        del self.cart_list[:]
        self.var_cname.set('')
        self.var_contact.set('')
        self.txt_bill_area.delete("1.0", "END")
        self.cartTitle.config(text=f"Cart \t Total Product: [0]")
        self.var_search.set('')
        self.clear_cart()
        self.show()
        self.show_cart()

    def update_date_time(self):
        time_ = time.strftime("%I:%M:%S")
        date_ = time.strftime("%d-%m-%Y")
        self.lbl_clock.config(text=f"Welcome to Inventory Management System\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
        self.lbl_clock.after(200, self.update_date_time)


if __name__ == "__main__":
    root = Tk()
    obj = BillClass(root)
    root.mainloop()
