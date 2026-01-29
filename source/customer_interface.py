import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import random
import string
import os
import re
import sys
import json
from source.data_manager import load_directory, load_orders, load_deliveries, load_products, save_products, check_order_exists, check_delivery_exists, add_order, add_delivery, save_users
import source.data_manager as data_manager
from source.models import User, Order, Delivery, STATUS
from source.from_login import FromLogin
from source.Mylibrary import check_email, check_ho_ten, check_password, check_phone

class CustomerInterface(tk.Tk):
    def __init__(self, user=None):
        super().__init__()
        self.title("Hệ Thống Đặt Hàng")
        self.geometry("1200x700")
        self.configure(bg="#f5f5f5")
        
        # Khởi tạo biến after_id
        self.after_id = None
        
        # Load dữ liệu
        # try:
        #     load_directory()
        # except Exception as e:
        #     messagebox.showerror("Lỗi", f"Không thể tải dữ liệu: {str(e)}")
        #     self.destroy()
        #     return
        
        # Người dùng hiện tại
        if user:
            self.current_user = user
        else:
            # Tạo một người dùng mặc định nếu không có
            self.current_user = User(1, "Khách hàng", "customer", "password", "customer@example.com", "0123456789", False)
        
        # Giỏ hàng
        self.cart = []
        
        # Load đơn hàng của người dùng sau khi đã khởi tạo current_user
        self.load_user_orders()
        
        # Thiết lập style
        self.setup_styles()
        
        # Tạo các frame chính
        self.create_main_frames()
        
        # Tạo tiêu đề và hiển thị thời gian
        self.create_header()
        
        # Tạo các frame nội dung
        self.create_content_frames()
        
        # Tạo menu
        self.create_menu()
        
        # Xử lý khi đóng cửa sổ
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # Hiển thị trang chủ mặc định
        self.show_products()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#f5f5f5")
        style.configure("TButton", background="#4CAF50", foreground="black", font=("Arial", 10, "bold"))
        style.configure("TLabel", background="#f5f5f5", font=("Arial", 10))
        style.configure("Header.TLabel", font=("Arial", 16, "bold"))
        style.configure("Treeview", background="#ffffff", foreground="black", fieldbackground="#ffffff", font=("Arial", 10))
        style.configure("Treeview.Heading", background="#3498db", foreground="white", font=("Arial", 11, "bold"), relief="flat")
        style.map("Treeview.Heading", background=[("active", "#2980b9")])
        style.map("TButton", background=[("active", "#45a049")])
    
    def create_main_frames(self):
        self.menu_frame = tk.Frame(self, bg="#2c3e50", width=200)
        self.header_frame = tk.Frame(self, bg="#3498db", height=60)
        self.content_frame = tk.Frame(self, bg="#f5f5f5")

        # Cấu hình grid
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)
        
        # Đặt các frame vào grid
        self.header_frame.grid(row=0, column=0, columnspan=2, sticky="nsew")
        self.menu_frame.grid(row=1, column=0, sticky="nsew")
        self.content_frame.grid(row=1, column=1, sticky="nsew")
        
        # Ngăn menu_frame co giãn
        self.menu_frame.grid_propagate(False)
        self.menu_frame.config(width=200)
        
        # Ngăn header_frame co giãn
        self.header_frame.grid_propagate(False)
        self.header_frame.config(height=60)
    
    def create_header(self):
        # Tiêu đề ứng dụng
        app_title = tk.Label(self.header_frame, text="HỆ THỐNG ĐẶT HÀNG TRỰC TUYẾN", 
                            font=("Arial", 16, "bold"), bg="#3498db", fg="white")
        app_title.pack(side="left", padx=20, pady=10)
        
        # Hiển thị thông tin người dùng
        user_info = tk.Label(self.header_frame, text=f"Xin chào, {self.current_user.name}", 
                            font=("Arial", 12), bg="#3498db", fg="white")
        user_info.pack(side="right", padx=20, pady=10)
        
        # Hiển thị thời gian
        self.time_label = tk.Label(self.header_frame, font=("Arial", 12), bg="#3498db", fg="white")
        self.time_label.pack(side="right", padx=20, pady=10)
        
        # Cập nhật thời gian
        self.update_time()
    
    def update_time(self):
        current_time = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.time_label.config(text=current_time)
        # Lưu lại ID của after để huỷ sau này
        self.after_id = self.after(1000, self.update_time)
    
    def on_close(self):
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn thoát chương trình?")
        if confirm:
            try:
                if self.after_id is not None:
                    self.after_cancel(self.after_id)
            except Exception as e:
                print(f"Lỗi khi hủy after_id: {str(e)}")
            self.destroy()
            sys.exit(0)
    
    def create_content_frames(self):
        self.frame_products = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_cart = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_orders = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_profile = tk.Frame(self.content_frame, bg="#f5f5f5")
        
        self.frame_list = [self.frame_products, self.frame_cart, self.frame_orders, self.frame_profile]
    
    def stop_frame(self):
        # Duyệt qua từng frame trong frame_list
        for frame in self.frame_list:
            if frame.winfo_ismapped():  # Kiểm tra xem frame có đang được hiển thị không
                frame.pack_forget()  # Ẩn frame nếu nó đang hiển thị
                for widget in frame.winfo_children():
                    widget.destroy()  # Xóa các widget con
    
    def create_menu(self):
        # Tạo các nút menu
        self.btn_products = tk.Button(self.menu_frame, text="📦 Sản Phẩm", font=("Arial", 12, "bold"), 
                                    bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                    command=self.show_products)
        self.btn_cart = tk.Button(self.menu_frame, text="🛒 Giỏ Hàng", font=("Arial", 12, "bold"), 
                                bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                command=self.show_cart)
        self.btn_orders = tk.Button(self.menu_frame, text="📋 Đơn Hàng Của Tôi", font=("Arial", 12, "bold"), 
                                  bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                  command=self.show_orders)
        self.btn_profile = tk.Button(self.menu_frame, text="👤 Thông Tin Cá Nhân", font=("Arial", 12, "bold"), 
                                   bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                   command=self.show_profile)
        self.btn_logout = tk.Button(self.menu_frame, text="🔒 Đăng Xuất", font=("Arial", 12, "bold"), 
                                  bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                  command=self.logout)
        
        # Hiệu ứng hover cho các nút
        for btn in [self.btn_products, self.btn_cart, self.btn_orders, self.btn_profile, self.btn_logout]:
            btn.bind("<Enter>", lambda e, b=btn: self.on_enter(e, b))
            btn.bind("<Leave>", lambda e, b=btn: self.on_leave(e, b))
        
        # Đặt các nút vào menu
        self.btn_products.pack(fill="x")
        self.btn_cart.pack(fill="x")
        self.btn_orders.pack(fill="x")
        self.btn_profile.pack(fill="x")
        self.btn_logout.pack(fill="x", side="bottom")
    
    def on_enter(self, e, btn):
        btn.config(bg="#34495e")
    
    def on_leave(self, e, btn):
        btn.config(bg="#2c3e50")
    
    def show_notification(self, title, message, type="info"):
        if type == "info":
            messagebox.showinfo(title, message)
        elif type == "warning":
            messagebox.showwarning(title, message)
        elif type == "error":
            messagebox.showerror(title, message)
    
    def generate_random_id(self):
        chars = string.ascii_uppercase + string.digits
        return ''.join(random.choice(chars) for _ in range(8))
    
    def logout(self):
        # Xác nhận đăng xuất
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn đăng xuất?")
        if confirm:
            self.destroy()
            # Ở đây có thể thêm code để quay lại màn hình đăng nhập
            app = FromLogin()
            app.RunFrom()
    
    def show_products(self):
        try:
            # Đảm bảo dữ liệu sản phẩm được cập nhật
            data_manager.products = []
            load_products()
            
            self.stop_frame()
            self.frame_products.pack(fill="both", expand=True, padx=10, pady=10)
            
            # Tiêu đề
            title_label = tk.Label(self.frame_products, text="DANH SÁCH SẢN PHẨM", font=("Arial", 16, "bold"), bg="#f5f5f5")
            title_label.pack(pady=(0, 10))
            
            # Danh sách sản phẩm
            products_frame = tk.Frame(self.frame_products, bg="#f5f5f5")
            products_frame.pack(fill="both", expand=True)
            
            # Tạo canvas để có thể cuộn
            canvas = tk.Canvas(products_frame, bg="#f5f5f5")
            scrollbar = ttk.Scrollbar(products_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg="#f5f5f5")
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(
                    scrollregion=canvas.bbox("all")
                )
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Hiển thị sản phẩm dạng lưới
            row = 0
            col = 0
            max_cols = 5  # Tăng số cột để hiển thị nhiều sản phẩm hơn
            
            # Hiển thị thông báo nếu không có sản phẩm
            if not data_manager.products:
                no_products = tk.Label(scrollable_frame, text="Không có sản phẩm nào", font=("Arial", 14), bg="#f5f5f5")
                no_products.grid(row=0, column=0, pady=50, padx=50)
                return
            
            # Hiển thị sản phẩm dạng lưới
            for product in data_manager.products:
                # Tạo card sản phẩm đơn giản
                self.create_simple_product_card(scrollable_frame, product, row, col)
                
                # Cập nhật vị trí cho sản phẩm tiếp theo
                col += 1
                if col >= max_cols:
                    col = 0
                    row += 1
        
            # Cấu hình grid
            for i in range(max_cols):
                scrollable_frame.columnconfigure(i, weight=1)
            
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể hiển thị sản phẩm: {str(e)}", "error")

    def create_simple_product_card(self, parent, product, row, col):
        try:
            # Tạo card sản phẩm đơn giản
            product_card = tk.Frame(parent, bg="#ffffff", bd=1, relief="solid", padx=5, pady=5, width=180, height=150)
            product_card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            product_card.grid_propagate(False)
        
            # Tên sản phẩm
            product_name = tk.Label(product_card, text=product.product_name, font=("Arial", 10, "bold"), bg="#ffffff", wraplength=170)
            product_name.pack(pady=(0, 5))
        
            # Giá sản phẩm
            product_price = tk.Label(product_card, text=f"{product.product_price:,.0f} VNĐ", font=("Arial", 10), bg="#ffffff", fg="#e74c3c")
            product_price.pack(pady=(0, 5))
        
            # Nút mua hàng
            buy_btn = tk.Button(product_card, text="Mua", font=("Arial", 9, "bold"), bg="#2ecc71", fg="white", padx=5, pady=2, bd=0,
                              command=lambda p=product: self.add_to_cart_quick(p))
            buy_btn.pack(pady=5)
        except Exception as e:
            print(f"Lỗi khi tạo card sản phẩm: {str(e)}")
    
    def add_to_cart_quick(self, product, quantity=1):
        try:
            # Cập nhật số lượng sản phẩm từ dữ liệu mới nhất
            for p in data_manager.products:
                if p.product_id == product.product_id:
                    product.product_quantity = p.product_quantity
                    break
            
            if quantity > product.product_quantity:
                self.show_notification("Lỗi", f"Chỉ còn {product.product_quantity} sản phẩm", "warning")
                return
            
            # Kiểm tra xem sản phẩm đã có trong giỏ hàng chưa
            for item in self.cart:
                if item["product"].product_id == product.product_id:
                    # Kiểm tra tổng số lượng sau khi thêm
                    total_quantity = item["quantity"] + quantity
                    if total_quantity > product.product_quantity:
                        self.show_notification("Lỗi", f"Tổng số lượng ({total_quantity}) vượt quá số lượng có sẵn ({product.product_quantity})", "warning")
                        return
                    
                    # Nếu đã có, tăng số lượng
                    item["quantity"] += quantity
                    self.show_notification("Thành công", f"Đã thêm {quantity} {product.product_name} vào giỏ hàng")
                    return
            
            # Nếu chưa có, thêm mới
            self.cart.append({
                "product": product,
                "quantity": quantity
            })
            
            self.show_notification("Thành công", f"Đã thêm {quantity} {product.product_name} vào giỏ hàng")
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể thêm vào giỏ hàng: {str(e)}", "error")
    
    def show_cart(self):
        try:
            self.stop_frame()
            self.frame_cart.pack(fill="both", expand=True, padx=10, pady=10)
        
            # Tiêu đề
            title_label = tk.Label(self.frame_cart, text="GIỎ HÀNG", font=("Arial", 16, "bold"), bg="#f5f5f5")
            title_label.pack(pady=(0, 10))
        
            # Danh sách sản phẩm trong giỏ hàng
            cart_frame = tk.Frame(self.frame_cart, bg="#ffffff", bd=1, relief="solid", padx=10, pady=10)
            cart_frame.pack(fill="both", expand=True, pady=(0, 10))
        
            if not self.cart:
                # Hiển thị thông báo nếu giỏ hàng trống
                empty_label = tk.Label(cart_frame, text="Giỏ hàng trống", font=("Arial", 14), bg="#ffffff")
                empty_label.pack(pady=50)
            
                # Nút tiếp tục mua hàng
                continue_btn = tk.Button(cart_frame, text="Mua hàng", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=15, pady=5, bd=0, command=self.show_products)
                continue_btn.pack(pady=10)
            else:
                # Cập nhật số lượng sản phẩm từ dữ liệu mới nhất
                for item in self.cart:
                    for p in data_manager.products:
                        if p.product_id == item["product"].product_id:
                            item["product"].product_quantity = p.product_quantity
                            break
            
                # Tạo Treeview cho giỏ hàng
                columns = ("Sản phẩm", "Đơn giá", "Số lượng", "Thành tiền", "")
                tree = ttk.Treeview(cart_frame, columns=columns, show="headings", height=10)
            
                # Định dạng cột
                for col in columns:
                    tree.heading(col, text=col)
                    if col == "Số lượng":
                        tree.column(col, width=80, anchor="center")
                    elif col == "Đơn giá" or col == "Thành tiền":
                        tree.column(col, width=120, anchor="e")
                    elif col == "":
                        tree.column(col, width=50, anchor="center")
                    else:
                        tree.column(col, width=200)
            
                # Thêm scrollbar
                scrollbar = ttk.Scrollbar(cart_frame, orient="vertical", command=tree.yview)
                tree.configure(yscrollcommand=scrollbar.set)
            
                tree.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")
            
                # Thêm dữ liệu vào bảng
                total_amount = 0
                for i, item in enumerate(self.cart):
                    product = item["product"]
                    quantity = item["quantity"]
                    amount = product.product_price * quantity
                    total_amount += amount
                
                    tree.insert("", "end", values=(
                        product.product_name,
                        f"{product.product_price:,.0f} VNĐ",
                        quantity,
                        f"{amount:,.0f} VNĐ",
                        "Xóa"
                    ))
            
                # Khung tổng tiền và thanh toán
                summary_frame = tk.Frame(self.frame_cart, bg="#f5f5f5")
                summary_frame.pack(fill="x", pady=(0, 10))
            
                # Tổng tiền
                total_frame = tk.Frame(summary_frame, bg="#f5f5f5")
                total_frame.pack(side="left")
            
                total_label = tk.Label(total_frame, text="Tổng tiền:", font=("Arial", 14, "bold"), bg="#f5f5f5")
                total_label.pack(side="left", padx=(0, 10))
            
                total_amount_label = tk.Label(total_frame, text=f"{total_amount:,.0f} VNĐ", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#e74c3c")
                total_amount_label.pack(side="left")
            
                # Nút thanh toán
                button_frame = tk.Frame(summary_frame, bg="#f5f5f5")
                button_frame.pack(side="right")
            
                continue_btn = tk.Button(button_frame, text="Tiếp tục mua", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=10, pady=5, bd=0, command=self.show_products)
                continue_btn.pack(side="left", padx=10)
            
                checkout_btn = tk.Button(button_frame, text="Thanh toán", font=("Arial", 12, "bold"), bg="#e74c3c", fg="white", padx=10, pady=5, bd=0, command=self.checkout)
                checkout_btn.pack(side="left")
            
                # Xử lý sự kiện khi nhấp vào nút "Xóa"
                def on_click(event):
                    region = tree.identify("region", event.x, event.y)
                    if region == "cell":
                        column = tree.identify_column(event.x)
                        if column == "#5":  # Cột "Xóa"
                            item_id = tree.identify_row(event.y)
                            if item_id:
                                item_index = tree.index(item_id)
                                self.remove_from_cart(item_index)
            
                tree.bind("<ButtonRelease-1>", on_click)
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể hiển thị giỏ hàng: {str(e)}", "error")
    
    def remove_from_cart(self, index):
        try:
            if 0 <= index < len(self.cart):
                product_name = self.cart[index]["product"].product_name
                del self.cart[index]
                self.show_notification("Thông báo", f"Đã xóa {product_name} khỏi giỏ hàng")
                self.show_cart()  # Cập nhật lại giao diện giỏ hàng
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể xóa sản phẩm khỏi giỏ hàng: {str(e)}", "error")
    
    def checkout(self):
        try:
            if not self.cart:
                self.show_notification("Thông báo", "Giỏ hàng của bạn đang trống")
                return
            
            # Tạo cửa sổ thanh toán
            checkout_window = tk.Toplevel(self)
            checkout_window.title("Thanh toán")
            # checkout_window.geometry("600x500")
            checkout_window.configure(bg="#ffffff")
            
            # Tiêu đề
            title_label = tk.Label(checkout_window, text="THANH TOÁN ĐƠN HÀNG", font=("Arial", 18, "bold"), bg="#ffffff")
            title_label.pack(pady=20)
            
            # Thông tin đơn hàng
            order_frame = tk.Frame(checkout_window, bg="#ffffff", padx=20, pady=10)
            order_frame.pack(fill="x")
            
            # Tạo bảng thông tin sản phẩm
            columns = ("Sản phẩm", "Đơn giá", "Số lượng", "Thành tiền")
            tree = ttk.Treeview(order_frame, columns=columns, show="headings", height=5)
            
            # Định dạng cột
            for col in columns:
                tree.heading(col, text=col)
                if col == "Số lượng":
                    tree.column(col, width=80, anchor="center")
                elif col == "Đơn giá" or col == "Thành tiền":
                    tree.column(col, width=150, anchor="e")
                else:
                    tree.column(col, width=200)
            
            tree.pack(fill="x", pady=10)
            
            # Thêm dữ liệu vào bảng
            total_amount = 0
            for item in self.cart:
                product = item["product"]
                quantity = item["quantity"]
                amount = product.product_price * quantity
                total_amount += amount
                
                tree.insert("", "end", values=(
                    product.product_name,
                    f"{product.product_price:,.0f} VNĐ",
                    quantity,
                    f"{amount:,.0f} VNĐ"
                ))
            
            # Tổng tiền
            total_frame = tk.Frame(order_frame, bg="#ffffff")
            total_frame.pack(fill="x", pady=10)
            
            total_label = tk.Label(total_frame, text="Tổng tiền:", font=("Arial", 14, "bold"), bg="#ffffff")
            total_label.pack(side="left")
            
            total_amount_label = tk.Label(total_frame, text=f"{total_amount:,.0f} VNĐ", font=("Arial", 14, "bold"), bg="#ffffff", fg="#e74c3c")
            total_amount_label.pack(side="right")
            
            # Thông tin giao hàng
            shipping_frame = tk.Frame(checkout_window, bg="#ffffff", padx=20, pady=10)
            shipping_frame.pack(fill="x")
            
            shipping_label = tk.Label(shipping_frame, text="THÔNG TIN GIAO HÀNG", font=("Arial", 14, "bold"), bg="#ffffff")
            shipping_label.pack(anchor="w", pady=(10, 20))
            
            # Form thông tin giao hàng
            form_frame = tk.Frame(shipping_frame, bg="#ffffff")
            form_frame.pack(fill="x")
            
            # Tên người nhận
            name_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            name_frame.pack(fill="x")
            
            name_label = tk.Label(name_frame, text="Họ tên:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            name_label.pack(side="left")
            
            name_var = tk.StringVar(value=self.current_user.name)
            name_entry = tk.Entry(name_frame, textvariable=name_var, font=("Arial", 12), width=40)
            name_entry.pack(side="left", fill="x", expand=True)
            
            # Số điện thoại
            phone_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            phone_frame.pack(fill="x")
            
            phone_label = tk.Label(phone_frame, text="Số điện thoại:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            phone_label.pack(side="left")
            
            phone_var = tk.StringVar(value=self.current_user.phone)
            phone_entry = tk.Entry(phone_frame, textvariable=phone_var, font=("Arial", 12), width=40)
            phone_entry.pack(side="left", fill="x", expand=True)
            
            # Địa chỉ
            address_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            address_frame.pack(fill="x")
            
            address_label = tk.Label(address_frame, text="Địa chỉ:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            address_label.pack(side="left")
            
            address_var = tk.StringVar()
            address_entry = tk.Entry(address_frame, textvariable=address_var, font=("Arial", 12), width=40)
            address_entry.pack(side="left", fill="x", expand=True)
            
            # Ghi chú
            note_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            note_frame.pack(fill="x")
            
            note_label = tk.Label(note_frame, text="Ghi chú:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            note_label.pack(side="left", anchor="n")
            
            note_text = tk.Text(note_frame, font=("Arial", 12), width=40, height=3)
            note_text.pack(side="left", fill="x", expand=True)
            
            # Nút đặt hàng
            def place_order():
                try:
                    # Kiểm tra thông tin
                    if not all([name_var.get(), phone_var.get(), address_var.get()]):
                        messagebox.showwarning("Lỗi", "Vui lòng nhập đầy đủ thông tin giao hàng", parent=checkout_window)
                        return
                    
                    # Cập nhật số lượng sản phẩm từ dữ liệu mới nhất
                    for item in self.cart:
                        for p in data_manager.products:
                            if p.product_id == item["product"].product_id:
                                item["product"].product_quantity = p.product_quantity
                                break
                    
                    # Kiểm tra lại số lượng sản phẩm
                    for item in self.cart:
                        product = item["product"]
                        quantity = item["quantity"]
                        if quantity > product.product_quantity:
                            messagebox.showwarning("Lỗi", f"Sản phẩm {product.product_name} chỉ còn {product.product_quantity} sản phẩm", parent=checkout_window)
                            return
                    
                    # Tạo đơn hàng mới - chỉ tạo một đơn hàng cho tất cả sản phẩm
                    order_id = self.generate_random_id()
                    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
                    
                    # Tạo giao hàng mới - chỉ tạo một giao hàng cho tất cả sản phẩm
                    delivery_id = self.generate_random_id()
                    new_delivery = Delivery(
                        delivery_id=delivery_id,
                        delivery_name=name_var.get(),
                        delivery_date=current_date,
                        delivery_status=STATUS[0]  # "Đang giao hàng"
                    )
                    
                    # Tạo một chuỗi mô tả tất cả sản phẩm trong đơn hàng
                    description = ""
                    
                    # Cập nhật số lượng sản phẩm
                    for item in self.cart:
                        product = item["product"]
                        quantity = item["quantity"]
                        
                        # Cập nhật số lượng sản phẩm trong database
                        for p in data_manager.products:
                            if p.product_id == product.product_id:
                                p.product_quantity -= quantity
                                break
                        
                        # Thêm thông tin sản phẩm vào mô tả
                        description=product.product_name
                    
                    # Hoàn thiện mô tả đơn hàng
                    product_description = description
                    
                    # Tạo một đơn hàng duy nhất cho tất cả sản phẩm
                    new_order = Order(
                        order_id=order_id,
                        user_name= self.current_user.name,  
                        order_creation_date=current_date,
                        quantity_delivered=len(self.cart),
                        product_name= product_description # Số lượng loại sản phẩm
                    )
                    
                    # Tạo dữ liệu đơn hàng người dùng để lưu vào file riêng
                    user_order_data = {
                        "user_id": self.current_user.id,
                        "order_id": order_id,
                        "delivery_id": delivery_id,
                        "order_date": current_date,
                        "customer_name": name_var.get(),
                        "customer_phone": phone_var.get(),
                        "customer_address": address_var.get(),
                        "customer_note": note_text.get("1.0", "end-1c"),
                        "total_amount": total_amount,
                        "products": [
                            {
                                "product_id": item["product"].product_id,
                                "product_name": item["product"].product_name,
                                "price": item["product"].product_price,
                                "quantity": item["quantity"],
                                "amount": item["product"].product_price * item["quantity"]
                            } for item in self.cart
                        ],
                        "status": STATUS[0]  # "Đang giao hàng"
                    }
                    
                    # Lưu đơn hàng người dùng vào file riêng
                    self.save_user_order(user_order_data)
                    
                    # Kiểm tra xem đơn hàng và giao hàng đã tồn tại chưa
                    if not check_order_exists(order_id):
                        add_order(new_order)

                    if not check_delivery_exists(delivery_id):
                        add_delivery(new_delivery)
                    
                    # Lưu thay đổi
                    save_products()
                    
                    # Xóa giỏ hàng
                    self.cart = []
                    
                    # Hiển thị thông báo
                    messagebox.showinfo("Thành công", "Đặt hàng thành công! Cảm ơn bạn đã mua hàng.", parent=checkout_window)
                    checkout_window.destroy()
                    
                    # Hiển thị đơn hàng
                    self.show_orders()
                except Exception as e:
                    messagebox.showerror("Lỗi", f"Không thể đặt hàng: {str(e)}", parent=checkout_window)
            
            button_frame = tk.Frame(checkout_window, bg="#ffffff", pady=20)
            button_frame.pack(fill="x")
            
            place_order_btn = tk.Button(button_frame, text="Đặt hàng", font=("Arial", 12, "bold"), bg="#e74c3c", fg="white", padx=20, pady=10, bd=0, command=place_order)
            place_order_btn.pack(side="right", padx=20)
            
            cancel_btn = tk.Button(button_frame, text="Hủy", font=("Arial", 12, "bold"), bg="#95a5a6", fg="white", padx=20, pady=10, bd=0, command=checkout_window.destroy)
            cancel_btn.pack(side="right")
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể hiển thị trang thanh toán: {str(e)}", "error")
    
    def save_user_order(self, order_data):
        """Lưu đơn hàng của người dùng vào file riêng"""
        try:
            # Tạo thư mục nếu chưa tồn tại
            user_orders_dir = os.path.join(data_manager.directory, "user_orders")
            if not os.path.exists(user_orders_dir):
                os.makedirs(user_orders_dir)
            
            # Đảm bảo current_user đã được khởi tạo và có id
            if not hasattr(self, 'current_user') or not hasattr(self.current_user, 'id'):
                print("Không thể lưu đơn hàng: Không có thông tin người dùng")
                return
                
            # Tạo file đơn hàng theo user_id
            user_orders_file = os.path.join(user_orders_dir, f"user_{self.current_user.id}_orders.json")
            
            # Đọc dữ liệu đơn hàng hiện có
            user_orders = []
            if os.path.exists(user_orders_file):
                with open(user_orders_file, "r", encoding="utf-8") as f:
                    try:
                        user_orders = json.load(f)
                    except json.JSONDecodeError:
                        user_orders = []
            
            # Kiểm tra xem đơn hàng đã tồn tại chưa
            order_exists = False
            for existing_order in user_orders:
                if existing_order.get("order_id") == order_data.get("order_id"):
                    order_exists = True
                    break
            
            # Chỉ thêm đơn hàng mới nếu nó chưa tồn tại
            if not order_exists:
                user_orders.append(order_data)
            
            # Lưu lại file
            with open(user_orders_file, "w", encoding="utf-8") as f:
                json.dump(user_orders, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Lỗi khi lưu đơn hàng người dùng: {str(e)}")
            raise
    
    def load_user_orders(self):
        """Tải đơn hàng của người dùng từ file riêng"""
        try:
            # Kiểm tra thư mục và file
            user_orders_dir = os.path.join(data_manager.directory, "user_orders")
            if not os.path.exists(user_orders_dir):
                os.makedirs(user_orders_dir)
            
            # Đảm bảo current_user đã được khởi tạo và có id
            if not hasattr(self, 'current_user') or not hasattr(self.current_user, 'id'):
                self.user_orders = []
                return
                
            user_orders_file = os.path.join(user_orders_dir, f"user_{self.current_user.id}_orders.json")
            
            # Đọc dữ liệu đơn hàng
            self.user_orders = []
            if os.path.exists(user_orders_file):
                with open(user_orders_file, "r", encoding="utf-8") as f:
                    try:
                        self.user_orders = json.load(f)
                    except json.JSONDecodeError:
                        self.user_orders = []
        except Exception as e:
            print(f"Lỗi khi tải đơn hàng người dùng: {str(e)}")
            self.user_orders = []
    
    def show_orders(self):
        try:
            # Đảm bảo dữ liệu được cập nhật
            data_manager.orders = []
            data_manager.deliveries = []
            load_orders()
            load_deliveries()
            self.load_user_orders()  # Tải đơn hàng của người dùng
            
            self.stop_frame()
            self.frame_orders.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Tiêu đề
            title_frame = tk.Frame(self.frame_orders, bg="#f5f5f5")
            title_frame.pack(fill="x", pady=(0, 20))
            
            title_label = tk.Label(title_frame, text="ĐƠN HÀNG CỦA TÔI", font=("Arial", 16, "bold"), bg="#f5f5f5")
            title_label.pack(side="left")
            
            # Danh sách đơn hàng
            orders_frame = tk.Frame(self.frame_orders, bg="#ffffff", bd=1, relief="solid", padx=15, pady=15)
            orders_frame.pack(fill="both", expand=True)
            
            # Tạo notebook cho các tab đơn hàng
            notebook = ttk.Notebook(orders_frame)
            notebook.pack(fill="both", expand=True)
            
            # Tab 1: Tất cả đơn hàng
            all_orders_tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(all_orders_tab, text="Tất cả đơn hàng")
            
            # Tab 2: Đang giao hàng
            pending_tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(pending_tab, text="Đang giao hàng")
            
            # Tab 3: Đã giao hàng
            completed_tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(completed_tab, text="Đã giao hàng")
            
            # Tab 4: Đã hủy
            canceled_tab = tk.Frame(notebook, bg="#ffffff")
            notebook.add(canceled_tab, text="Đã hủy")
            
            # Hiển thị đơn hàng trong tab "Tất cả đơn hàng"
            self.display_orders(all_orders_tab, "all")
            
            # Hiển thị đơn hàng trong tab "Đang giao hàng"
            self.display_orders(pending_tab, STATUS[0])  # "Đang giao hàng"
            
            # Hiển thị đơn hàng trong tab "Đã giao hàng"
            self.display_orders(completed_tab, STATUS[1])  # "Đã giao hàng"
            
            # Hiển thị đơn hàng trong tab "Đã hủy"
            self.display_orders(canceled_tab, STATUS[2])  # "Đã hủy"
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể hiển thị đơn hàng: {str(e)}", "error")
    
    def display_orders(self, parent, status):
        try:
            # Tạo Treeview cho đơn hàng
            columns = ("Mã đơn hàng", "Ngày đặt", "Sản phẩm", "Tổng tiền", "Trạng thái")
            tree = ttk.Treeview(parent, columns=columns, show="headings", height=15)
            
            # Định dạng cột
            for col in columns:
                tree.heading(col, text=col)
                if col == "Mã đơn hàng":
                    tree.column(col, width=100, anchor="center")
                elif col == "Tổng tiền":
                    tree.column(col, width=150, anchor="e")
                elif col == "Trạng thái":
                    tree.column(col, width=120, anchor="center")
                else:
                    tree.column(col, width=200)
            
            # Thêm scrollbar
            scrollbar = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Lọc đơn hàng từ file riêng của người dùng
            user_orders = []
            
            if hasattr(self, 'user_orders'):
                for order in self.user_orders:
                    # Tạo mô tả sản phẩm
                    product_description = ", ".join([f"{p['product_name']} (x{p['quantity']})" for p in order["products"]])
                    
                    # Thêm vào danh sách đơn hàng
                    user_orders.append({
                        "order_id": order["order_id"],
                        "date": order["order_date"],
                        "product": product_description,
                        "total_amount": order["total_amount"],
                        "status": order["status"]
                    })
            
            # Lọc theo trạng thái nếu cần
            if status != "all":
                user_orders = [order for order in user_orders if order["status"] == status]
            
            # Thêm dữ liệu vào bảng
            for order in user_orders:
                item_id = tree.insert("", "end", values=(
                    order["order_id"],
                    order["date"],
                    order["product"],
                    f"{order['total_amount']:,.0f} VNĐ",
                    order["status"]
                ))
                
                # Đổi màu dựa trên trạng thái
                if order["status"] == STATUS[1]:  # "Đã giao hàng"
                    tree.item(item_id, tags=("completed",))
                elif order["status"] == STATUS[2]:  # "Đã hủy"
                    tree.item(item_id, tags=("canceled",))
            
            # Thiết lập màu cho các trạng thái
            tree.tag_configure("completed", background="#e8f5e9")
            tree.tag_configure("canceled", background="#ffebee")
            
            # Hiển thị thông báo nếu không có đơn hàng
            if not user_orders:
                tree.pack_forget()
                scrollbar.pack_forget()
                
                no_orders_label = tk.Label(parent, text="Không có đơn hàng nào", font=("Arial", 14), bg="#ffffff")
                no_orders_label.pack(pady=50)
                
                # Nút quay lại mua hàng
                back_btn = tk.Button(parent, text="Quay lại mua hàng", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=20, pady=10, bd=0, command=self.show_products)
                back_btn.pack(pady=20)
        except Exception as e:
            print(f"Lỗi khi hiển thị đơn hàng: {str(e)}")
            # Hiển thị thông báo lỗi
            error_label = tk.Label(parent, text=f"Lỗi khi hiển thị đơn hàng: {str(e)}", font=("Arial", 14), bg="#ffffff", fg="red")
            error_label.pack(pady=50)
    
    def show_profile(self):
        try:
            self.stop_frame()
            self.frame_profile.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Tiêu đề
            title_frame = tk.Frame(self.frame_profile, bg="#f5f5f5")
            title_frame.pack(fill="x", pady=(0, 20))
            
            title_label = tk.Label(title_frame, text="THÔNG TIN CÁ NHÂN", font=("Arial", 16, "bold"), bg="#f5f5f5")
            title_label.pack(side="left")
            
            # Khung thông tin cá nhân
            profile_frame = tk.Frame(self.frame_profile, bg="#ffffff", bd=1, relief="solid", padx=30, pady=30)
            profile_frame.pack(fill="x", pady=(0, 20))
            
            # Avatar
            avatar_frame = tk.Frame(profile_frame, bg="#ffffff")
            avatar_frame.pack(pady=(0, 20))
            
            # Tạo avatar đơn giản
            avatar_canvas = tk.Canvas(avatar_frame, width=100, height=100, bg="#3498db", highlightthickness=0)
            avatar_canvas.create_text(50, 50, text=self.current_user.name[0].upper(), fill="white", font=("Arial", 36, "bold"))
            avatar_canvas.pack()
            
            # Thông tin người dùng
            info_frame = tk.Frame(profile_frame, bg="#ffffff")
            info_frame.pack(fill="x")
            
            # Tạo các trường thông tin
            fields = [
                ("Họ tên:", self.current_user.name),
                ("Tên đăng nhập:", self.current_user.username),
                ("Email:", self.current_user.email),
                ("Số điện thoại:", self.current_user.phone)
            ]
            
            for label_text, value in fields:
                field_frame = tk.Frame(info_frame, bg="#ffffff", pady=10)
                field_frame.pack(fill="x")
                
                label = tk.Label(field_frame, text=label_text, width=15, font=("Arial", 12, "bold"), bg="#ffffff", anchor="w")
                label.pack(side="left")
                
                value_label = tk.Label(field_frame, text=value, font=("Arial", 12), bg="#ffffff", anchor="w")
                value_label.pack(side="left", padx=10)
            
            # Nút chỉnh sửa thông tin
            edit_btn = tk.Button(profile_frame, text="Chỉnh sửa thông tin", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=20, pady=10, bd=0, command=self.edit_profile)
            edit_btn.pack(pady=20)
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể hiển thị thông tin cá nhân: {str(e)}", "error")
    
    def edit_profile(self):
        try:
            # Tạo cửa sổ chỉnh sửa thông tin
            edit_window = tk.Toplevel(self)
            edit_window.title("Chỉnh sửa thông tin cá nhân")
            # edit_window.geometry("500x400")
            edit_window.configure(bg="#ffffff")
            
            # Tiêu đề
            title_label = tk.Label(edit_window, text="CHỈNH SỬA THÔNG TIN CÁ NHÂN", font=("Arial", 16, "bold"), bg="#ffffff")
            title_label.pack(pady=20)
            
            # Form chỉnh sửa
            form_frame = tk.Frame(edit_window, bg="#ffffff", padx=20, pady=10)
            form_frame.pack(fill="both", expand=True)
            
            # Tạo các trường thông tin
            name_var = tk.StringVar(value=self.current_user.name)
            email_var = tk.StringVar(value=self.current_user.email)
            phone_var = tk.StringVar(value=self.current_user.phone)
            password_var = tk.StringVar(value=self.current_user.password)
            
            # Họ tên
            name_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            name_frame.pack(fill="x")
            
            name_label = tk.Label(name_frame, text="Họ tên:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            name_label.pack(side="left")
            
            name_entry = tk.Entry(name_frame, textvariable=name_var, font=("Arial", 12), width=30)
            name_entry.pack(side="left", fill="x", expand=True)
            
            # Email
            email_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            email_frame.pack(fill="x")
            
            email_label = tk.Label(email_frame, text="Email:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            email_label.pack(side="left")
            
            email_entry = tk.Entry(email_frame, textvariable=email_var, font=("Arial", 12), width=30)
            email_entry.pack(side="left", fill="x", expand=True)
            
            # Số điện thoại
            phone_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            phone_frame.pack(fill="x")
            
            phone_label = tk.Label(phone_frame, text="Số điện thoại:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            phone_label.pack(side="left")
            
            phone_entry = tk.Entry(phone_frame, textvariable=phone_var, font=("Arial", 12), width=30)
            phone_entry.pack(side="left", fill="x", expand=True)
            
            # Mật khẩu
            password_frame = tk.Frame(form_frame, bg="#ffffff", pady=5)
            password_frame.pack(fill="x")
            
            password_label = tk.Label(password_frame, text="Mật khẩu:", font=("Arial", 12), bg="#ffffff", width=15, anchor="w")
            password_label.pack(side="left")
            
            password_entry = tk.Entry(password_frame, textvariable=password_var, font=("Arial", 12), width=30, show="*")
            password_entry.pack(side="left", fill="x", expand=True)
            
            # Nút lưu thay đổi
            # def save_changes():
            #     try:
            #         # Cập nhật thông tin người dùng
            #         self.current_user.name = name_var.get()
            #         self.current_user.email = email_var.get()
            #         self.current_user.phone = phone_var.get()
            #         self.current_user.password = password_var.get()
                    
            #         # Cập nhật trong danh sách người dùng
            #         updated = False
            #         for i, user in enumerate(data_manager.users):
            #             if user.id == self.current_user.id:
            #                 data_manager.users[i] = self.current_user
            #                 updated = True
            #                 break
                    
            #         if not updated:
            #             data_manager.users.append(self.current_user)
                    
            #         # Lưu thay đổi
            #         save_users()
                    
            #         # Hiển thị thông báo
            #         messagebox.showinfo("Thành công", "Đã cập nhật thông tin cá nhân", parent=edit_window)
            #         edit_window.destroy()
                    
            #         # Cập nhật lại giao diện
            #         self.show_profile()
            #     except Exception as e:
            #         messagebox.showerror("Lỗi", f"Không thể cập nhật thông tin: {str(e)}", parent=edit_window)
            def save_changes():
                try:
                    name = name_var.get().strip()
                    email = email_var.get().strip()
                    phone = phone_var.get().strip()
                    password = password_var.get().strip()

                    # Kiểm tra không được để trống
                    if not name or not email or not phone or not password:
                        messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ tất cả các trường.", parent=edit_window)
                        return
                    
                    # Kiểm tra họ tên: chỉ chữ và khoảng trắng
                    if not re.match(r"^[a-zA-ZÀ-ỹ\s]+$", name):
                        messagebox.showwarning("Cảnh báo", "Họ tên không hợp lệ. Chỉ được chứa chữ cái và khoảng trắng.", parent=edit_window)
                        return

                    # Kiểm tra định dạng email đơn giản
                    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
                    if not re.match(email_pattern, email):
                        messagebox.showwarning("Cảnh báo", "Email không hợp lệ.", parent=edit_window)
                        return

                    # Kiểm tra số điện thoại chỉ chứa số và có độ dài hợp lý
                    if not phone.isdigit() or not (10 <= len(phone) <= 11):
                        messagebox.showwarning("Cảnh báo", "Số điện thoại không hợp lệ. Chỉ chứa chữ số và có từ 10 đến 11 ký tự.", parent=edit_window)
                        return

                    # Kiểm tra mật khẩu: ít nhất 8 ký tự, có chữ và số, kí tự đặt biệt
                    if len(password) < 8 or not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password) or not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                        messagebox.showwarning("Cảnh báo", "Mật khẩu phải có ít nhất 8 ký tự, bao gồm cả chữ và số, kí tự đặc biệt.", parent=edit_window)
                        return

                    # Cập nhật thông tin người dùng
                    self.current_user.name = name
                    self.current_user.email = email
                    self.current_user.phone = phone
                    self.current_user.password = password

                    # Cập nhật trong danh sách người dùng
                    updated = False
                    for i, user in enumerate(data_manager.users):
                        if user.id == self.current_user.id:
                            data_manager.users[i] = self.current_user
                            updated = True
                            break

                    if not updated:
                        data_manager.users.append(self.current_user)

                    # Lưu thay đổi
                    save_users()

                    messagebox.showinfo("Thành công", "Đã cập nhật thông tin cá nhân", parent=edit_window)
                    edit_window.destroy()
                    self.show_profile()

                except Exception as e:
                    messagebox.showerror("Lỗi", f"Không thể cập nhật thông tin: {str(e)}", parent=edit_window)



            button_frame = tk.Frame(edit_window, bg="#ffffff", pady=20)
            button_frame.pack(fill="x")
            
            save_btn = tk.Button(button_frame, text="Lưu thay đổi", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=20, pady=10, bd=0, command=save_changes)
            save_btn.pack(side="right", padx=20)
            
            cancel_btn = tk.Button(button_frame, text="Hủy", font=("Arial", 12, "bold"), bg="#95a5a6", fg="white", padx=20, pady=10, bd=0, command=edit_window.destroy)
            cancel_btn.pack(side="right")
        except Exception as e:
            self.show_notification("Lỗi", f"Không thể mở cửa sổ chỉnh sửa: {str(e)}", "error")

    


    def RunFrom(self):
        self.mainloop()

    def DestroyFrom(self):
        self.destroy()