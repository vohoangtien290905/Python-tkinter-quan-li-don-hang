import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import datetime
import random
import string
from source.models import User, Product, Order, Delivery, STATUS
from source.data_manager import save_users, save_products, save_orders, save_deliveries, load_orders, load_deliveries, load_products, check_order_exists, check_delivery_exists, add_order, add_delivery, load_users
import source.data_manager as data_manager
# Lớp quản lý tài khoản
class TaiKhoanManager:
    def __init__(self, app):
        self.app = app
        self.frame = app.frame_TaiKhoang
    
    def show(self):
        self.app.stop_frame()
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tiêu đề
        title_frame = tk.Frame(self.frame, bg="#f5f5f5")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="QUẢN LÝ TÀI KHOẢN", font=("Arial", 16, "bold"), bg="#f5f5f5")
        title_label.pack(side="left")
        
        # Khung nhập liệu
        input_frame = tk.Frame(self.frame, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        input_frame.pack(fill="x", pady=(0, 20))
        
        # Biến lưu trữ dữ liệu nhập
        self.var_name = tk.StringVar()
        self.var_username = tk.StringVar()
        self.var_password = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_phone = tk.StringVar()
        self.var_is_admin = tk.BooleanVar()
        
        # Tạo grid cho input_frame
        for i in range(3):
            input_frame.rowconfigure(i, weight=1, minsize=40)
        for i in range(6):
            input_frame.columnconfigure(i, weight=1)
        
        # Các ô nhập liệu
        tk.Label(input_frame, text="Họ tên:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_name, font=("Arial", 11), width=25).grid(row=0, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Tên đăng nhập:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=2, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_username, font=("Arial", 11), width=25).grid(row=0, column=3, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Mật khẩu:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_password, font=("Arial", 11), width=25, show="*").grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Email:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=2, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_email, font=("Arial", 11), width=25).grid(row=1, column=3, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Số điện thoại:", font=("Arial", 11), bg="#ffffff").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_phone, font=("Arial", 11), width=25).grid(row=2, column=1, sticky="w", padx=5, pady=5)
        
        admin_frame = tk.Frame(input_frame, bg="#ffffff")
        admin_frame.grid(row=2, column=2, columnspan=2, sticky="w", padx=5, pady=5)
        
        tk.Checkbutton(admin_frame, text="Quyền Admin", font=("Arial", 11), variable=self.var_is_admin, bg="#ffffff").pack(side="left")
        
        # Khung danh sách tài khoản
        list_frame = tk.Frame(self.frame, bg="#ffffff")
        list_frame.pack(fill="both", expand=True)
        
        # Tạo Treeview
        columns = ("ID", "Họ tên", "Tên đăng nhập", "Email", "Số điện thoại", "Quyền")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Định dạng cột
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Quyền":
                self.tree.column(col, width=80, anchor="center")
            else:
                self.tree.column(col, width=150)
        
        # Thêm scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Các nút chức năng
        button_frame = tk.Frame(self.frame, bg="#f5f5f5", pady=10)
        button_frame.pack(fill="x")
        
        add_btn = tk.Button(button_frame, text="➕ Thêm", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", padx=20, pady=5, bd=0, command=self.add_user)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = tk.Button(button_frame, text="✒️ Sửa", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", padx=20, pady=5, bd=0, command=self.edit_user)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(button_frame, text="⛔ Xóa", font=("Arial", 11, "bold"), bg="#f44336", fg="white", padx=20, pady=5, bd=0, command=self.delete_user)
        delete_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(button_frame, text="♻️ Làm mới", font=("Arial", 11, "bold"), bg="#607d8b", fg="white", padx=20, pady=5, bd=0, command=self.clear_fields)
        clear_btn.pack(side="left", padx=5)
        
        # Gán các hàm cho sự kiện
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        
        # Load dữ liệu ban đầu
        self.load_data()
    
    def load_data(self):
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Thêm dữ liệu mới
        for user in data_manager.users:
            self.tree.insert("", "end", values=(
                user.id,
                user.name,
                user.username,
                user.email,
                user.phone,
                "Admin" if user.is_admin else "User"
            ))
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Tìm user tương ứng
            for user in data_manager.users:
                if str(user.id) == str(values[0]):
                    self.var_name.set(user.name)
                    self.var_username.set(user.username)
                    self.var_password.set(user.password)
                    self.var_email.set(user.email)
                    self.var_phone.set(user.phone)
                    self.var_is_admin.set(user.is_admin)
                    break
    
    def add_user(self):
        # Kiểm tra dữ liệu nhập
        if not all([self.var_name.get(), self.var_username.get(), self.var_password.get(), self.var_email.get(), self.var_phone.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        # Kiểm tra username đã tồn tại chưa
        for user in data_manager.users:
            if user.username == self.var_username.get():
                self.app.show_notification("Lỗi", "Tên đăng nhập đã tồn tại", "warning")
                return
        
        # Tạo ID mới
        new_id = self.app.generate_random_id()
        
        # Tạo user mới
        new_user = User(
            id=new_id,
            name=self.var_name.get(),
            username=self.var_username.get(),
            password=self.var_password.get(),
            email=self.var_email.get(),
            phone=self.var_phone.get(),
            is_admin=self.var_is_admin.get()
        )
        
        # Thêm vào danh sách và lưu
        data_manager.users.append(new_user)
        save_users()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã thêm tài khoản mới")
    
    def edit_user(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn tài khoản cần sửa", "warning")
            return
        
        # Lấy ID của user cần sửa
        item = self.tree.item(selected[0])
        user_id = item['values'][0]
        
        # Kiểm tra dữ liệu nhập
        if not all([self.var_name.get(), self.var_username.get(), self.var_password.get(), self.var_email.get(), self.var_phone.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        # Kiểm tra username đã tồn tại chưa (trừ user hiện tại)
        for user in data_manager.users:
            if user.username == self.var_username.get() and str(user.id) != str(user_id):
                self.app.show_notification("Lỗi", "Tên đăng nhập đã tồn tại", "warning")
                return
        
        # Cập nhật thông tin
        for user in data_manager.users:
            if str(user.id) == str(user_id):
                user.name = self.var_name.get()
                user.username = self.var_username.get()
                user.password = self.var_password.get()
                user.email = self.var_email.get()
                user.phone = self.var_phone.get()
                user.is_admin = self.var_is_admin.get()
                break
        
        # Lưu thay đổi
        save_users()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã cập nhật tài khoản")
    
    def delete_user(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn tài khoản cần xóa", "warning")
            return
        
        # Xác nhận xóa
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa tài khoản này?")
        if not confirm:
            return
        
        # Lấy ID của user cần xóa
        item = self.tree.item(selected[0])
        user_id = item['values'][0]
        
        # Xóa user
        # global users
        data_manager.users = [user for user in data_manager.users if str(user.id) != str(user_id)]
        
        # Lưu thay đổi
        save_users()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã xóa tài khoản")
    
    def clear_fields(self):
        self.var_name.set("")
        self.var_username.set("")
        self.var_password.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_is_admin.set(False)
        
        # Bỏ chọn trong tree
        for selected_item in self.tree.selection():
            self.tree.selection_remove(selected_item)


# Lớp quản lý sản phẩm
class SanPhamManager:
    def __init__(self, app):
        self.app = app
        self.frame = app.frame_SanPham
    
    def show(self):
        self.app.stop_frame()
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tiêu đề
        title_frame = tk.Frame(self.frame, bg="#f5f5f5")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="QUẢN LÝ SẢN PHẨM", font=("Arial", 16, "bold"), bg="#f5f5f5")
        title_label.pack(side="left")
        
        # Khung nhập liệu
        input_frame = tk.Frame(self.frame, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        input_frame.pack(fill="x", pady=(0, 20))
        
        # Biến lưu trữ dữ liệu nhập
        self.var_name = tk.StringVar()
        self.var_price = tk.StringVar()
        self.var_quantity = tk.StringVar()
        
        # Tạo grid cho input_frame
        for i in range(2):
            input_frame.rowconfigure(i, weight=1, minsize=40)
        for i in range(6):
            input_frame.columnconfigure(i, weight=1)
        
        # Các ô nhập liệu
        tk.Label(input_frame, text="Tên sản phẩm:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_name, font=("Arial", 11), width=25).grid(row=0, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Giá (VNĐ):", font=("Arial", 11), bg="#ffffff").grid(row=0, column=2, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_price, font=("Arial", 11), width=25).grid(row=0, column=3, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Số lượng:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_quantity, font=("Arial", 11), width=25).grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        # Khung danh sách sản phẩm
        list_frame = tk.Frame(self.frame, bg="#ffffff")
        list_frame.pack(fill="both", expand=True)
        
        # Tạo Treeview
        columns = ("ID", "Tên sản phẩm", "Giá (VNĐ)", "Số lượng")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Định dạng cột
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Giá (VNĐ)" or col == "Số lượng":
                self.tree.column(col, width=120, anchor="center")
            else:
                self.tree.column(col, width=300)
        
        # Thêm scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Các nút chức năng
        button_frame = tk.Frame(self.frame, bg="#f5f5f5", pady=10)
        button_frame.pack(fill="x")
        
        add_btn = tk.Button(button_frame, text="➕ Thêm", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", padx=20, pady=5, bd=0, command=self.add_product)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = tk.Button(button_frame, text="✒️ Sửa", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", padx=20, pady=5, bd=0, command=self.edit_product)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(button_frame, text="⛔ Xóa", font=("Arial", 11, "bold"), bg="#f44336", fg="white", padx=20, pady=5, bd=0, command=self.delete_product)
        delete_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(button_frame, text="♻️ Làm mới", font=("Arial", 11, "bold"), bg="#607d8b", fg="white", padx=20, pady=5, bd=0, command=self.clear_fields)
        clear_btn.pack(side="left", padx=5)
        
        # Gán các hàm cho sự kiện
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        
        # Load dữ liệu ban đầu
        self.load_data()
    
    def load_data(self):
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Thêm dữ liệu mới
        for product in data_manager.products:
            self.tree.insert("", "end", values=(
                product.product_id,
                product.product_name,
                f"{product.product_price:,.0f}",
                product.product_quantity
            ))
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Tìm product tương ứng
            for product in data_manager.products:
                if str(product.product_id) == str(values[0]):
                    self.var_name.set(product.product_name)
                    self.var_price.set(product.product_price)
                    self.var_quantity.set(product.product_quantity)
                    break
    
    def add_product(self):
        # Kiểm tra dữ liệu nhập
        if not all([self.var_name.get(), self.var_price.get(), self.var_quantity.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        try:
            price = float(self.var_price.get())
            quantity = int(self.var_quantity.get())
            
            if price <= 0 or quantity < 0:
                self.app.show_notification("Lỗi", "Giá phải lớn hơn 0, số lượng phải không âm", "warning")
                return
        except ValueError:
            self.app.show_notification("Lỗi", "Giá và số lượng phải là số", "warning")
            return
        
        # Tạo ID mới
        new_id = self.app.generate_random_id()
        
        # Tạo sản phẩm mới
        new_product = Product(
            product_id=new_id,
            product_name=self.var_name.get(),
            product_price=price,
            product_quantity=quantity
        )
        
        # Thêm vào danh sách và lưu
        data_manager.products.append(new_product)
        save_products()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã thêm sản phẩm mới")
    
    def edit_product(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn sản phẩm cần sửa", "warning")
            return
        
        # Lấy ID của sản phẩm cần sửa
        item = self.tree.item(selected[0])
        product_id = item['values'][0]
        
        # Kiểm tra dữ liệu nhập
        if not all([self.var_name.get(), self.var_price.get(), self.var_quantity.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        try:
            price = float(self.var_price.get())
            quantity = int(self.var_quantity.get())
            
            if price <= 0 or quantity < 0:
                self.app.show_notification("Lỗi", "Giá phải lớn hơn 0, số lượng phải không âm", "warning")
                return
        except ValueError:
            self.app.show_notification("Lỗi", "Giá và số lượng phải là số", "warning")
            return
        
        # Cập nhật thông tin
        for product in data_manager.products:
            if str(product.product_id) == str(product_id):
                product.product_name = self.var_name.get()
                product.product_price = price
                product.product_quantity = quantity
                break
        
        # Lưu thay đổi
        save_products()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã cập nhật sản phẩm")
    
    def delete_product(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn sản phẩm cần xóa", "warning")
            return
        
        # Xác nhận xóa
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa sản phẩm này?")
        if not confirm:
            return
        
        # Lấy ID của sản phẩm cần xóa
        item = self.tree.item(selected[0])
        product_id = item['values'][0]
        
        # Xóa sản phẩm
        
        data_manager.products = [product for product in data_manager.products if str(product.product_id) != str(product_id)]
        
        # Lưu thay đổi
        save_products()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã xóa sản phẩm")
    
    def clear_fields(self):
        self.var_name.set("")
        self.var_price.set("")
        self.var_quantity.set("")
        
        # Bỏ chọn trong tree
        for selected_item in self.tree.selection():
            self.tree.selection_remove(selected_item)


# Lớp quản lý đơn hàng
class DonHangManager:
    def __init__(self, app):
        self.app = app
        self.frame = app.frame_DonHang
    
    def show(self):
        self.app.stop_frame()
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tiêu đề
        title_frame = tk.Frame(self.frame, bg="#f5f5f5")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="QUẢN LÝ ĐƠN HÀNG", font=("Arial", 16, "bold"), bg="#f5f5f5")
        title_label.pack(side="left")
        
        # Khung nhập liệu
        input_frame = tk.Frame(self.frame, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        input_frame.pack(fill="x", pady=(0, 20))
        
        # Biến lưu trữ dữ liệu nhập
        self.var_customer = tk.StringVar()
        self.var_product = tk.StringVar()
        self.var_quantity = tk.StringVar()
        self.var_date = tk.StringVar()
        
        # Thiết lập ngày hiện tại
        current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.var_date.set(current_date)
        
        # Tạo grid cho input_frame
        for i in range(2):
            input_frame.rowconfigure(i, weight=1, minsize=40)
        for i in range(6):
            input_frame.columnconfigure(i, weight=1)
        
        # Các ô nhập liệu
        tk.Label(input_frame, text="Khách hàng:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        
        # Dropdown cho khách hàng
        customer_names = [user.name for user in data_manager.users if not user.is_admin]
        customer_dropdown = ttk.Combobox(input_frame, textvariable=self.var_customer, values=customer_names, font=("Arial", 11), width=23)
        customer_dropdown.grid(row=0, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Sản phẩm:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=2, sticky="e", padx=5, pady=5)
        
        # Dropdown cho sản phẩm
        product_names = [product.product_name for product in data_manager.products]
        product_dropdown = ttk.Combobox(input_frame, textvariable=self.var_product, values=product_names, font=("Arial", 11), width=23)
        product_dropdown.grid(row=0, column=3, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Số lượng:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_quantity, font=("Arial", 11), width=25).grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Ngày đặt:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=2, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_date, font=("Arial", 11), width=25, state="readonly").grid(row=1, column=3, sticky="w", padx=5, pady=5)
        
        # Khung danh sách đơn hàng
        list_frame = tk.Frame(self.frame, bg="#ffffff")
        list_frame.pack(fill="both", expand=True)
        
        # Tạo Treeview
        columns = ("ID", "Khách hàng", "Sản phẩm", "Số lượng", "Ngày đặt", "Tổng tiền (VNĐ)")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Định dạng cột
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Số lượng":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Tổng tiền (VNĐ)":
                self.tree.column(col, width=150, anchor="center")
            else:
                self.tree.column(col, width=150)
        
        # Thêm scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Các nút chức năng
        button_frame = tk.Frame(self.frame, bg="#f5f5f5", pady=10)
        button_frame.pack(fill="x")
        
        add_btn = tk.Button(button_frame, text="➕ Thêm", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", padx=20, pady=5, bd=0, command=self.add_order)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = tk.Button(button_frame, text="✒️ Sửa", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", padx=20, pady=5, bd=0, command=self.edit_order)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(button_frame, text="⛔ Xóa", font=("Arial", 11, "bold"), bg="#f44336", fg="white", padx=20, pady=5, bd=0, command=self.delete_order)
        delete_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(button_frame, text="♻️ Làm mới", font=("Arial", 11, "bold"), bg="#607d8b", fg="white", padx=20, pady=5, bd=0, command=self.clear_fields)
        clear_btn.pack(side="left", padx=5)
        
        # Gán các hàm cho sự kiện
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        
        # Load dữ liệu ban đầu
        self.load_data()
    
    def load_data(self):
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Thêm dữ liệu mới
        for order in data_manager.orders:
            # Tìm sản phẩm tương ứng để tính tổng tiền
            product = None
            for p in data_manager.products:
                if p.product_name == order.product_name:
                    product = p
                    break
            
            total_amount = order.quantity_delivered * (product.product_price if product else 0)
            
            self.tree.insert("", "end", values=(
                order.order_id,
                order.user_name,
                order.product_name if product else "N/A",
                order.quantity_delivered,
                order.order_creation_date,
                f"{total_amount:,.0f}"
            ))
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Tìm order tương ứng
            for order in data_manager.orders:
                if str(order.order_id) == str(values[0]):
                    self.var_customer.set(order.user_name)
                    self.var_product.set(values[2])  # Lấy từ giá trị hiển thị
                    self.var_quantity.set(order.quantity_delivered)
                    self.var_date.set(order.order_creation_date)
                    break
    
    def add_order(self):
        # Kiểm tra dữ liệu nhập
        if not all([self.var_customer.get(), self.var_product.get(), self.var_quantity.get(), self.var_date.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        try:
            quantity = int(self.var_quantity.get())
            
            if quantity <= 0:
                self.app.show_notification("Lỗi", "Số lượng phải lớn hơn 0", "warning")
                return
        except ValueError:
            self.app.show_notification("Lỗi", "Số lượng phải là số nguyên", "warning")
            return
        
        # Kiểm tra sản phẩm có đủ số lượng không
        product = None
        for p in data_manager.products:
            if p.product_name == self.var_product.get():
                product = p
                break
        
        if not product:
            self.app.show_notification("Lỗi", "Không tìm thấy sản phẩm", "warning")
            return
        
        if product.product_quantity < quantity:
            self.app.show_notification("Lỗi", f"Sản phẩm chỉ còn {product.product_quantity} sản phẩm", "warning")
            return
        
        # Tạo ID mới
        new_id = self.app.generate_random_id()
        
        # Tạo đơn hàng mới
        new_order = Order(
            order_id=new_id,
            user_name=self.var_customer.get(),
            order_creation_date=self.var_date.get(),
            quantity_delivered=quantity,
            product_name=self.var_product.get()
        )
        
        # Thêm vào danh sách và lưu
        if not check_order_exists(new_id):
            add_order(new_order)
        
        # Cập nhật số lượng sản phẩm
        product.product_quantity -= quantity
        save_products()
        
        # Tạo giao hàng mới
        new_delivery_id = self.app.generate_random_id()
        new_delivery = Delivery(
            delivery_id=new_delivery_id,
            delivery_name=self.var_customer.get(),
            delivery_date=self.var_date.get(),
            delivery_status="Đang giao hàng"
        )
        
        # Thêm vào danh sách và lưu
        if not check_delivery_exists(new_delivery_id):
            add_delivery(new_delivery)
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã thêm đơn hàng mới")
    
    def edit_order(self):
        # Phương thức sửa đơn hàng
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn đơn hàng cần sửa", "warning")
            return
        
        # Lấy ID của đơn hàng cần sửa
        item = self.tree.item(selected[0])
        order_id = item['values'][0]
        
        # Kiểm tra dữ liệu nhập
        if not all([self.var_customer.get(), self.var_product.get(), self.var_quantity.get(), self.var_date.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        try:
            quantity = int(self.var_quantity.get())
            
            if quantity <= 0:
                self.app.show_notification("Lỗi", "Số lượng phải lớn hơn 0", "warning")
                return
        except ValueError:
            self.app.show_notification("Lỗi", "Số lượng phải là số nguyên", "warning")
            return
        
        # Tìm đơn hàng cần sửa
        order = None
        for o in data_manager.orders:
            if str(o.order_id) == str(order_id):
                order = o
                break
        
        if not order:
            self.app.show_notification("Lỗi", "Không tìm thấy đơn hàng", "warning")
            return
        
        # Tìm sản phẩm
        product = None
        for p in data_manager.products:
            if p.product_name == self.var_product.get():
                product = p
                break
        
        if not product:
            self.app.show_notification("Lỗi", "Không tìm thấy sản phẩm", "warning")
            return
        
        # Tính toán số lượng sản phẩm cần điều chỉnh
        quantity_diff = quantity - order.quantity_delivered
        
        if quantity_diff > 0 and product.product_quantity < quantity_diff:
            self.app.show_notification("Lỗi", f"Sản phẩm chỉ còn {product.product_quantity} sản phẩm", "warning")
            return
        
        # Cập nhật đơn hàng
        order.user_name = self.var_customer.get()
        order.order_creation_date = self.var_date.get()
        order.quantity_delivered = quantity
        
        # Cập nhật số lượng sản phẩm
        product.product_quantity -= quantity_diff
        
        # Lưu thay đổi
        save_orders()
        save_products()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã cập nhật đơn hàng")
    
    def delete_order(self):
        # global orders
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn đơn hàng cần xóa", "warning")
            return
        
        # Xác nhận xóa
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa đơn hàng này?")
        if not confirm:
            return
        
        # Lấy ID của đơn hàng cần xóa
        item = self.tree.item(selected[0])
        order_id = item['values'][0]
        
        # Tìm đơn hàng cần xóa
        order = None
        for o in data_manager.orders:
            if str(o.order_id) == str(order_id):
                order = o
                break
        
        if not order:
            self.app.show_notification("Lỗi", "Không tìm thấy đơn hàng", "warning")
            return
        
        # Tìm sản phẩm để hoàn lại số lượng
        product_name = item['values'][2]
        product = None
        for p in data_manager.products:
            if p.product_name == product_name:
                product = p
                break
        
        if product:
            product.product_quantity += order.quantity_delivered
            save_products()
        
        # Xóa đơn hàng
        
        data_manager.orders = [o for o in data_manager.orders if str(o.order_id) != str(order_id)]
        save_orders()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã xóa đơn hàng")
    
    def clear_fields(self):
        self.var_customer.set("")
        self.var_product.set("")
        self.var_quantity.set("")
        self.var_date.set(datetime.datetime.now().strftime("%Y-%m-%d"))
        
        # Bỏ chọn trong tree
        for selected_item in self.tree.selection():
            self.tree.selection_remove(selected_item)


# Lớp quản lý giao hàng
class GiaoHangManager:
    def __init__(self, app):
        self.app = app
        self.frame = app.frame_GiaoHang
    
    def show(self):
        self.app.stop_frame()
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tiêu đề
        title_frame = tk.Frame(self.frame, bg="#f5f5f5")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="QUẢN LÝ GIAO HÀNG", font=("Arial", 16, "bold"), bg="#f5f5f5")
        title_label.pack(side="left")
        
        # Khung nhập liệu
        input_frame = tk.Frame(self.frame, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        input_frame.pack(fill="x", pady=(0, 20))
        
        # Biến lưu trữ dữ liệu nhập
        self.var_customer = tk.StringVar()
        self.var_date = tk.StringVar()
        self.var_status = tk.StringVar()
        
        # Thiết lập giá trị mặc định
        self.var_status.set("Đang giao hàng")
        
        # Tạo grid cho input_frame
        for i in range(2):
            input_frame.rowconfigure(i, weight=1, minsize=40)
        for i in range(6):
            input_frame.columnconfigure(i, weight=1)
        
        # Các ô nhập liệu
        tk.Label(input_frame, text="Khách hàng:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        
        # Dropdown cho khách hàng
        customer_names = [user.name for user in data_manager.users if not user.is_admin]
        customer_dropdown = ttk.Combobox(input_frame, textvariable=self.var_customer, values=customer_names, font=("Arial", 11), width=23)
        customer_dropdown.grid(row=0, column=1, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Ngày giao:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=2, sticky="e", padx=5, pady=5)
        tk.Entry(input_frame, textvariable=self.var_date, font=("Arial", 11), width=25).grid(row=0, column=3, sticky="w", padx=5, pady=5)
        
        tk.Label(input_frame, text="Trạng thái:", font=("Arial", 11), bg="#ffffff").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        
        # Dropdown cho trạng thái
        status_dropdown = ttk.Combobox(input_frame, textvariable=self.var_status, values=["Đang giao hàng", "Đã giao hàng", "Đã hủy"], font=("Arial", 11), width=23)
        status_dropdown.grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        # Khung danh sách giao hàng
        list_frame = tk.Frame(self.frame, bg="#ffffff")
        list_frame.pack(fill="both", expand=True)
        
        # Tạo Treeview
        columns = ("ID", "Khách hàng", "Ngày giao", "Trạng thái")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Định dạng cột
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Trạng thái":
                self.tree.column(col, width=150, anchor="center")
            else:
                self.tree.column(col, width=200)
        
        # Thêm scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Các nút chức năng
        button_frame = tk.Frame(self.frame, bg="#f5f5f5", pady=10)
        button_frame.pack(fill="x")
        
        add_btn = tk.Button(button_frame, text="➕ Thêm", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", padx=20, pady=5, bd=0, command=self.add_delivery)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = tk.Button(button_frame, text="✒️ Sửa", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", padx=20, pady=5, bd=0, command=self.edit_delivery)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(button_frame, text="⛔ Xóa", font=("Arial", 11, "bold"), bg="#f44336", fg="white", padx=20, pady=5, bd=0, command=self.delete_delivery)
        delete_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(button_frame, text="♻️ Làm mới", font=("Arial", 11, "bold"), bg="#607d8b", fg="white", padx=20, pady=5, bd=0, command=self.clear_fields)
        clear_btn.pack(side="left", padx=5)
        
        # Gán các hàm cho sự kiện
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        
        # Load dữ liệu ban đầu
        self.load_data()
    
    def load_data(self):
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Thêm dữ liệu mới
        for delivery in data_manager.deliveries:
            item_id = self.tree.insert("", "end", values=(
                delivery.delivery_id,
                delivery.delivery_name,
                delivery.delivery_date,
                delivery.delivery_status
            ))
            
            # Đổi màu dựa trên trạng thái
            if delivery.delivery_status == "Đã giao hàng":
                self.tree.item(item_id, tags=("completed",))
            elif delivery.delivery_status == "Đã hủy":
                self.tree.item(item_id, tags=("canceled",))
        
        # Thiết lập màu cho các trạng thái
        self.tree.tag_configure("completed", background="#e8f5e9")
        self.tree.tag_configure("canceled", background="#ffebee")
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Tìm delivery tương ứng
            for delivery in data_manager.deliveries:
                if str(delivery.delivery_id) == str(values[0]):
                    self.var_customer.set(delivery.delivery_name)
                    self.var_date.set(delivery.delivery_date)
                    self.var_status.set(delivery.delivery_status)
                    break
    
    def add_delivery(self):
        # Kiểm tra dữ liệu nhập
        if not all([self.var_customer.get(), self.var_date.get(), self.var_status.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        # Tạo ID mới
        new_id = self.app.generate_random_id()
        
        # Tạo giao hàng mới
        new_delivery = Delivery(
            delivery_id=new_id,
            delivery_name=self.var_customer.get(),
            delivery_date=self.var_date.get(),
            delivery_status=self.var_status.get()
        )
        
        # Thêm vào danh sách và lưu
        if not check_delivery_exists(new_id):
            add_delivery(new_delivery)
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã thêm giao hàng mới")
    
    def edit_delivery(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn giao hàng cần sửa", "warning")
            return
        
        # Lấy ID của giao hàng cần sửa
        item = self.tree.item(selected[0])
        delivery_id = item['values'][0]
        
        # Kiểm tra dữ liệu nhập
        if not all([self.var_customer.get(), self.var_date.get(), self.var_status.get()]):
            self.app.show_notification("Lỗi", "Vui lòng nhập đầy đủ thông tin", "warning")
            return
        
        # Cập nhật thông tin
        for delivery in data_manager.deliveries:
            if str(delivery.delivery_id) == str(delivery_id):
                delivery.delivery_name = self.var_customer.get()
                delivery.delivery_date = self.var_date.get()
                delivery.delivery_status = self.var_status.get()
                break
        
        # Lưu thay đổi
        save_deliveries()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã cập nhật giao hàng")
    
    def delete_delivery(self):
        selected = self.tree.selection()
        if not selected:
            self.app.show_notification("Lỗi", "Vui lòng chọn giao hàng cần xóa", "warning")
            return
        
        # Xác nhận xóa
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa giao hàng này?")
        if not confirm:
            return
        
        #
        # Lấy ID của giao hàng cần xóa
        item = self.tree.item(selected[0])
        delivery_id = item['values'][0]
        
        # Xóa giao hàng
        # global deliveries
        data_manager.deliveries = [d for d in data_manager.deliveries if str(d.delivery_id) != str(delivery_id)]
        
        # Lưu thay đổi
        save_deliveries()
        
        # Cập nhật giao diện
        self.load_data()
        self.clear_fields()
        
        self.app.show_notification("Thành công", "Đã xóa giao hàng")
    
    def clear_fields(self):
        self.var_customer.set("")
        self.var_date.set("")
        self.var_status.set("Đang giao hàng")
        
        # Bỏ chọn trong tree
        for selected_item in self.tree.selection():
            self.tree.selection_remove(selected_item)


# Lớp quản lý thống kê
class ThongKeManager:
    def __init__(self, app):
        self.app = app
        self.frame = app.frame_ThongKe
    
    def show(self):
        self.app.stop_frame()
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tiêu đề
        title_frame = tk.Frame(self.frame, bg="#f5f5f5")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="THỐNG KÊ", font=("Arial", 16, "bold"), bg="#f5f5f5")
        title_label.pack(side="left")
        
        # Tạo notebook cho các tab thống kê
        notebook = ttk.Notebook(self.frame)
        notebook.pack(fill="both", expand=True)
        
        # Tab 1: Thống kê đơn hàng
        tab_orders = tk.Frame(notebook, bg="#ffffff")
        notebook.add(tab_orders, text="Thống kê đơn hàng")
        
        # Tab 2: Thống kê sản phẩm
        tab_products = tk.Frame(notebook, bg="#ffffff")
        notebook.add(tab_products, text="Thống kê sản phẩm")
        
        # Tab 3: Thống kê doanh thu
        tab_revenue = tk.Frame(notebook, bg="#ffffff")
        notebook.add(tab_revenue, text="Thống kê doanh thu")
        
        # Hiển thị thống kê đơn hàng
        self.show_order_stats(tab_orders)
        
        # Hiển thị thống kê sản phẩm
        self.show_product_stats(tab_products)
        
        # Hiển thị thống kê doanh thu
        self.show_revenue_stats(tab_revenue)
    
    def show_order_stats(self, parent):
        # Khung thông tin tổng quan
        overview_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        overview_frame.pack(fill="x", pady=(10, 20))
        
        # Tính toán số liệu
        total_orders = len(data_manager.orders)
        pending_orders = sum(1 for d in data_manager.deliveries if d.delivery_status == "Đang giao hàng")
        completed_orders = sum(1 for d in data_manager.deliveries if d.delivery_status == "Đã giao hàng")
        canceled_orders = sum(1 for d in data_manager.deliveries if d.delivery_status == "Đã hủy")
        
        # Hiển thị số liệu
        stats_frame = tk.Frame(overview_frame, bg="#ffffff")
        stats_frame.pack(fill="x")
        
        # Tạo grid cho stats_frame
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)
        
        # Tổng đơn hàng
        total_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        total_frame.grid(row=0, column=0)
        
        tk.Label(total_frame, text="Tổng đơn hàng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(total_frame, text=str(total_orders), font=("Arial", 24, "bold"), bg="#ffffff", fg="#3498db").pack(pady=10)
        
        # Đơn hàng đang giao
        pending_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        pending_frame.grid(row=0, column=1)
        
        tk.Label(pending_frame, text="Đang giao hàng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(pending_frame, text=str(pending_orders), font=("Arial", 24, "bold"), bg="#ffffff", fg="#f39c12").pack(pady=10)
        
        # Đơn hàng đã giao
        completed_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        completed_frame.grid(row=0, column=2)
        
        tk.Label(completed_frame, text="Đã giao hàng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(completed_frame, text=str(completed_orders), font=("Arial", 24, "bold"), bg="#ffffff", fg="#2ecc71").pack(pady=10)
        
        # Đơn hàng đã hủy
        canceled_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        canceled_frame.grid(row=0, column=3)
        
        tk.Label(canceled_frame, text="Đã hủy", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(canceled_frame, text=str(canceled_orders), font=("Arial", 24, "bold"), bg="#ffffff", fg="#e74c3c").pack(pady=10)
        
        # Biểu đồ thống kê
        chart_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        chart_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Tạo biểu đồ tròn
        fig, ax = plt.subplots(figsize=(8, 6))

        # Dữ liệu cho biểu đồ
        labels = ['Đang giao hàng', 'Đã giao hàng', 'Đã hủy']
        sizes = [pending_orders, completed_orders, canceled_orders]
        colors = ['#f39c12', '#2ecc71', '#e74c3c']
        explode = (0.1, 0, 0)  # Tách phần đang giao hàng

        # Kiểm tra dữ liệu trước khi vẽ
        total = sum(sizes)
        if total > 0 and all(isinstance(x, (int, float)) and x >= 0 for x in sizes):
            ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                autopct='%1.1f%%', shadow=True, startangle=90)
            ax.axis('equal')
            plt.title('Thống kê trạng thái đơn hàng')
        else:
            ax.text(0.5, 0.5, 'Không có dữ liệu thống kê hợp lệ',
                    horizontalalignment='center', verticalalignment='center',
                    fontsize=14, color='gray')
            ax.axis('off')  # Ẩn trục khi không có dữ liệu

        # Hiển thị biểu đồ trong Tkinter
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    
    def show_product_stats(self, parent):
        # Khung thông tin tổng quan
        overview_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        overview_frame.pack(fill="x", pady=(10, 20))
        
        # Tính toán số liệu
        total_products = len(data_manager.products)
        total_quantity = sum(p.product_quantity for p in data_manager.products)
        out_of_stock = sum(1 for p in data_manager.products if p.product_quantity == 0)
        low_stock = sum(1 for p in data_manager.products if 0 < p.product_quantity <= 10)
        
        # Hiển thị số liệu
        stats_frame = tk.Frame(overview_frame, bg="#ffffff")
        stats_frame.pack(fill="x")
        
        # Tạo grid cho stats_frame
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)
        
        # Tổng sản phẩm
        total_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        total_frame.grid(row=0, column=0)
        
        tk.Label(total_frame, text="Tổng sản phẩm", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(total_frame, text=str(total_products), font=("Arial", 24, "bold"), bg="#ffffff", fg="#3498db").pack(pady=10)
        
        # Tổng số lượng
        quantity_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        quantity_frame.grid(row=0, column=1)
        #
        tk.Label(quantity_frame, text="Tổng số lượng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(quantity_frame, text=str(total_quantity), font=("Arial", 24, "bold"), bg="#ffffff", fg="#9b59b6").pack(pady=10)
        
        # Hết hàng
        out_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        out_frame.grid(row=0, column=2)
        
        tk.Label(out_frame, text="Hết hàng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(out_frame, text=str(out_of_stock), font=("Arial", 24, "bold"), bg="#ffffff", fg="#e74c3c").pack(pady=10)
        
        # Sắp hết hàng
        low_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        low_frame.grid(row=0, column=3)
        
        tk.Label(low_frame, text="Sắp hết hàng", font=("Arial", 12, "bold"), bg="#ffffff").pack()
        tk.Label(low_frame, text=str(low_stock), font=("Arial", 24, "bold"), bg="#ffffff", fg="#f39c12").pack(pady=10)
        
        # Biểu đồ thống kê
        chart_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        chart_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Tạo biểu đồ cột
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Lấy 10 sản phẩm có số lượng cao nhất
        top_products = sorted(data_manager.products, key=lambda p: p.product_quantity, reverse=True)[:10]
        
        # Dữ liệu cho biểu đồ
        product_names = [p.product_name for p in top_products]
        quantities = [p.product_quantity for p in top_products]
        
        # Vẽ biểu đồ
        bars = ax.bar(product_names, quantities, color='#3498db')
        
        # Thêm giá trị lên đầu cột
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1, '%d' % int(height), ha='center', va='bottom')
        
        plt.title('Top 10 sản phẩm có số lượng cao nhất')
        plt.xlabel('Sản phẩm')
        plt.ylabel('Số lượng')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        # Hiển thị biểu đồ trong Tkinter
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def show_revenue_stats(self, parent):
        # Khung thông tin tổng quan
        overview_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        overview_frame.pack(fill="x", pady=(10, 20))
        
        # Tính toán doanh thu
        total_revenue = 0
        for order in data_manager.orders:
            # Tìm sản phẩm tương ứng để tính doanh thu
            for product in data_manager.products:
                if product.product_name in order.product_name:
                    total_revenue += order.quantity_delivered * product.product_price
                    break
        
        # Hiển thị số liệu
        stats_frame = tk.Frame(overview_frame, bg="#ffffff")
        stats_frame.pack(fill="x")
        
        # Tạo grid cho stats_frame
        stats_frame.columnconfigure(0, weight=1)
        
        # Tổng doanh thu
        total_frame = tk.Frame(stats_frame, bg="#ffffff", padx=10, pady=10)
        total_frame.grid(row=0, column=0)
        
        tk.Label(total_frame, text="Tổng doanh thu", font=("Arial", 14, "bold"), bg="#ffffff").pack()
        tk.Label(total_frame, text=f"{total_revenue:,.0f} VNĐ", font=("Arial", 28, "bold"), bg="#ffffff", fg="#2ecc71").pack(pady=10)
        
        # Biểu đồ thống kê
        chart_frame = tk.Frame(parent, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        chart_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Tạo biểu đồ đường
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Tạo dữ liệu theo ngày
        order_dates = {}
        for order in data_manager.orders:
            date = order.order_creation_date
            if date not in order_dates:
                order_dates[date] = 0
            
            # Tìm sản phẩm tương ứng để tính doanh thu
            for product in data_manager.products:
                if product.product_name in order.product_name:
                    order_dates[date] += order.quantity_delivered * product.product_price
                    break
        
        # Sắp xếp theo ngày
        sorted_dates = sorted(order_dates.items())
        dates = [d[0] for d in sorted_dates]
        revenues = [d[1] for d in sorted_dates]
        
        # Vẽ biểu đồ
        ax.plot(dates, revenues, marker='o', linestyle='-', color='#3498db', linewidth=2, markersize=8)
        
        plt.title('Doanh thu theo ngày')
        plt.xlabel('Ngày')
        plt.ylabel('Doanh thu (VNĐ)')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        
        # Hiển thị biểu đồ trong Tkinter
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
