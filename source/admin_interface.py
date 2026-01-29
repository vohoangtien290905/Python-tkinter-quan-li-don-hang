import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import sys
from source.data_manager import load_directory, load_users, load_orders, load_deliveries, load_products
import source.data_manager as data_manager
from source.admin_managers import TaiKhoanManager, SanPhamManager, DonHangManager, GiaoHangManager, ThongKeManager
from source.from_login import FromLogin

class DeliveryManagementSystem(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hệ Thống Quản Lý Đơn Hàng và Giao Hàng")
        self.geometry("1200x700")
        self.configure(bg="#f5f5f5")
        
        # Load dữ liệu
        # load_directory()
        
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

        self.show_thong_ke()
        
        # Xử lý khi đóng cửa sổ
        self.protocol("WM_DELETE_WINDOW", self.on_close)
    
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
        app_title = tk.Label(self.header_frame, text="HỆ THỐNG QUẢN LÝ ĐƠN HÀNG VÀ GIAO HÀNG", 
                            font=("Arial", 16, "bold"), bg="#3498db", fg="white")
        app_title.pack(side="left", padx=20, pady=10)
        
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
                if hasattr(self, "after_id"):
                    self.after_cancel(self.after_id)  # Huỷ lặp thời gian
            except Exception as e:
                print(f"Lỗi huỷ after: {e}")
            self.destroy()  # Đóng cửa sổ chính
            sys.exit(0)      # Thoát hoàn toàn chương trình

    
    def create_content_frames(self):
        self.frame_TaiKhoang = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_SanPham = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_DonHang = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_GiaoHang = tk.Frame(self.content_frame, bg="#f5f5f5")
        self.frame_ThongKe = tk.Frame(self.content_frame, bg="#f5f5f5")
        
        self.frame_list = [self.frame_TaiKhoang, self.frame_SanPham, self.frame_DonHang, self.frame_GiaoHang, self.frame_ThongKe]
    
    def stop_frame(self):
        # Duyệt qua từng frame trong frame_list
        for frame in self.frame_list:
            if frame.winfo_ismapped():  # Kiểm tra xem frame có đang được hiển thị không
                frame.pack_forget()  # Ẩn frame nếu nó đang hiển thị
                for widget in frame.winfo_children():
                    widget.destroy()  # Xóa các widget con
    
    def create_menu(self):
        # Tạo các nút menu
        self.btn_TaiKhoang = tk.Button(self.menu_frame, text="👤 Tài Khoản", font=("Arial", 12, "bold"), 
                                      bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                      command=self.show_tai_khoan)
        self.btn_SanPham = tk.Button(self.menu_frame, text="📦 Sản Phẩm", font=("Arial", 12, "bold"), 
                                    bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                    command=self.show_san_pham)
        self.btn_DonHang = tk.Button(self.menu_frame, text="📄 Đơn Hàng", font=("Arial", 12, "bold"), 
                                    bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                    command=self.show_don_hang)
        self.btn_GiaoHang = tk.Button(self.menu_frame, text="🚚 Giao Hàng", font=("Arial", 12, "bold"), 
                                     bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                     command=self.show_giao_hang)
        self.btn_ThongKe = tk.Button(self.menu_frame, text="📊 Thống Kê", font=("Arial", 12, "bold"), 
                                    bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", 
                                    command=self.show_thong_ke)
        self.btn_DangXuat = tk.Button(self.menu_frame, text="🔒 Đăng Xuất", font=("Arial", 12, "bold"), 
                                     bg="#2c3e50", fg="white", bd=0, padx=10, pady=15, anchor="w", command=self.Go_Login)
        
        # Hiệu ứng hover cho các nút
        for btn in [self.btn_TaiKhoang, self.btn_SanPham, self.btn_DonHang, self.btn_GiaoHang, self.btn_ThongKe, self.btn_DangXuat]:
            btn.bind("<Enter>", lambda e, b=btn: self.on_enter(e, b))
            btn.bind("<Leave>", lambda e, b=btn: self.on_leave(e, b))
        
        # Đặt các nút vào menu
        self.btn_TaiKhoang.pack(fill="x")
        self.btn_SanPham.pack(fill="x")
        self.btn_DonHang.pack(fill="x")
        self.btn_GiaoHang.pack(fill="x")
        self.btn_ThongKe.pack(fill="x")
        self.btn_DangXuat.pack(fill="x", side="bottom")
    
    def on_enter(self, e, btn):
        btn.config(bg="#34495e")
    
    def on_leave(self, e, btn):
        btn.config(bg="#2c3e50")
    
    def generate_random_id(self):
        import random
        import string
        chars = string.ascii_uppercase + string.digits
        return ''.join(random.choice(chars) for _ in range(8))
    
    def show_notification(self, title, message, type="info"):
        if type == "info":
            messagebox.showinfo(title, message)
        elif type == "warning":
            messagebox.showwarning(title, message)
        elif type == "error":
            messagebox.showerror(title, message)
    
    # Các phương thức hiển thị màn hình
    def show_tai_khoan(self):
        data_manager.users = []
        load_users()
        self.tai_khoan_manager = TaiKhoanManager(self)
        self.tai_khoan_manager.show()
    
    def show_san_pham(self):
        data_manager.products = []
        load_products()
        self.san_pham_manager = SanPhamManager(self)
        self.san_pham_manager.show()
    
    def show_don_hang(self):
        data_manager.orders = []
        load_orders()
        self.don_hang_manager = DonHangManager(self)
        self.don_hang_manager.show()
    
    def show_giao_hang(self):
        data_manager.deliveries = []
        load_deliveries()
        self.giao_hang_manager = GiaoHangManager(self)
        self.giao_hang_manager.show()
    
    def show_thong_ke(self):
        data_manager.users = []
        data_manager.products = []
        data_manager.orders = []
        data_manager.deliveries = []
        load_directory()
        self.thong_ke_manager = ThongKeManager(self)
        self.thong_ke_manager.show()

    def RunFrom(self):
        self.mainloop()
    
    def DestroyFrom(self):
        self.destroy()

    def Go_Login(self):
        # Xác nhận đăng xuất
        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn đăng xuất?")
        if confirm:
            try:
                if hasattr(self, "after_id"):
                    self.after_cancel(self.after_id)  # Huỷ lặp thời gian
            except Exception as e:
                print(f"Lỗi huỷ after: {e}")
            self.destroy()
            # sys.exit()
            # Ở đây có thể thêm code để quay lại màn hình đăng nhập
            app = FromLogin()
            app.RunFrom()
    
