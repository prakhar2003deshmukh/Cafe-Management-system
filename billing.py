import tkinter as tk
from tkinter import messagebox
import qrcode
from PIL import Image, ImageTk

class BillingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Café Billing System")
        self.root.geometry("900x600")
        self.root.configure(bg="#fafafa")

        self.bill_no = 101
        self.customer_name = tk.StringVar()
        self.mobile_no = tk.StringVar()
        self.menu_items = {
            "Tea": 10,
            "Coffee": 20,
            "Sandwich": 30,
            "Dosa": 40,
            "Pav Bhaji": 30
        }
        self.qty_vars = {item: tk.IntVar(value=0) for item in self.menu_items}

        # -------- Title --------
        title = tk.Label(root, text="☕ Café Billing System",
                         font=("Arial", 20, "bold"), bg="#333", fg="white", pady=10)
        title.pack(fill="x")

        # -------- Customer Frame --------
        cust_frame = tk.Frame(root, bg="#fafafa")
        cust_frame.pack(pady=10)

        tk.Label(cust_frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, padx=5)
        tk.Entry(cust_frame, textvariable=self.customer_name, font=("Arial", 12)).grid(row=0, column=1, padx=5)

        tk.Label(cust_frame, text="Mobile:", font=("Arial", 12)).grid(row=0, column=2, padx=5)
        tk.Entry(cust_frame, textvariable=self.mobile_no, font=("Arial", 12)).grid(row=0, column=3, padx=5)

        # -------- Menu Frame --------
        menu_frame = tk.Frame(root, bg="#fafafa")
        menu_frame.pack(side="left", padx=20, pady=10)

        tk.Label(menu_frame, text="Menu", font=("Arial", 16, "bold"), bg="#fafafa", fg="black").pack()

        for idx, (item, price) in enumerate(self.menu_items.items()):
            frame = tk.Frame(menu_frame, bg="#fafafa")
            frame.pack(pady=5, anchor="w")

            tk.Label(frame, text=f"{item} - ₹{price}", font=("Arial", 12)).pack(side="left")
            qty_box = tk.Spinbox(frame, from_=0, to=20, width=5,
                                 textvariable=self.qty_vars[item], font=("Arial", 12))
            qty_box.pack(side="left", padx=10)

        # -------- Bill Frame --------
        self.bill_frame = tk.Frame(root, bg="#f9f9f9", bd=2, relief="ridge")
        self.bill_frame.pack(side="right", padx=20, pady=10, fill="both", expand=True)

        tk.Label(self.bill_frame, text="Bill Preview", font=("Arial", 16, "bold"), bg="#f9f9f9").pack()
        self.bill_text = tk.Text(self.bill_frame, font=("Arial", 12), height=20, width=50)
        self.bill_text.pack(pady=5)

        # -------- Buttons --------
        btn_frame = tk.Frame(self.bill_frame, bg="#f9f9f9")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Generate Bill", font=("Arial", 12, "bold"),
                  bg="#28a745", fg="white", command=self.generate_bill).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="Generate QR Payment", font=("Arial", 12, "bold"),
                  bg="#007BFF", fg="white", command=self.generate_qr).grid(row=0, column=1, padx=10)

    def generate_bill(self):
        self.bill_text.delete(1.0, tk.END)
        self.bill_amount = 0
        self.bill_text.insert(tk.END, f"Bill No: {self.bill_no}\n")
        self.bill_text.insert(tk.END, f"Customer: {self.customer_name.get()}  Mobile: {self.mobile_no.get()}\n")
        self.bill_text.insert(tk.END, "-"*40 + "\n")

        for item, price in self.menu_items.items():
            qty = self.qty_vars[item].get()
            if qty > 0:
                cost = qty * price
                self.bill_amount += cost
                self.bill_text.insert(tk.END, f"{item} x {qty} = ₹{cost}\n")

        gst = self.bill_amount * 0.18
        total_bill = self.bill_amount + gst
        self.total_bill = total_bill

        self.bill_text.insert(tk.END, "-"*40 + "\n")
        self.bill_text.insert(tk.END, f"GST: ₹{gst:.2f}\n")
        self.bill_text.insert(tk.END, f"Total: ₹{total_bill:.2f}\n")

    def generate_qr(self):
        if not hasattr(self, "total_bill"):
            messagebox.showerror("Error", "Generate bill first!")
            return

        name = self.customer_name.get()
        mob = self.mobile_no.get()

        if len(mob) != 10:
            messagebox.showerror("Error", "Enter a valid 10-digit mobile number")
            return

        upi_id = "prakhardeshmukh12a@okhdfcbank"
        upi_url = f"upi://pay?pa={upi_id}&pn={name}&am={self.total_bill}&cu=INR&tn={self.bill_no}"

        qr = qrcode.make(upi_url)
        qr.save("payment.png")

        qr_img = Image.open("payment.png")
        qr_img = qr_img.resize((150, 150))
        qr_photo = ImageTk.PhotoImage(qr_img)

        qr_label = tk.Label(self.bill_frame, image=qr_photo, bg="#f9f9f9")
        qr_label.image = qr_photo
        qr_label.pack()

        messagebox.showinfo("QR Generated", "Scan QR to pay!")

# ----------------
# Run the App
# ----------------
root = tk.Tk()
app = BillingApp(root)
root.mainloop()
