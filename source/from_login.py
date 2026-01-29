import tkinter as tk
import sys
from tkinter import messagebox
from PIL import Image, ImageTk
from source.data_manager import users, load_directory

class FromLogin(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Login Form")
        self.resizable(False, False)
        self.config(bg="#ffffff")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1, minsize=400)

        for i in range(8):
            self.rowconfigure(i, weight=1, minsize=75)

        self.var_show_password = tk.IntVar()

        self.load_images()
        self.create_widgets()
        self.arrange_widgets()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def load_images(self):
        self.img_user = ImageTk.PhotoImage(Image.open("image/user.png").resize((100, 100)))
        self.img_tk = ImageTk.PhotoImage(Image.open("image/account.png").resize((25, 25)))
        self.img_mk = ImageTk.PhotoImage(Image.open("image/padlock.png").resize((25, 25)))

    def create_widgets(self):
        self.logo_user = tk.Label(self, image=self.img_user, bg="#ffffff")
        self.lb_welcome = tk.Label(self, text="WELCOME LOGIN", font=("Cooper Black", 18), bg="#ffffff", foreground="black")

        self.lb_tk = tk.Label(self, image=self.img_tk, bg="#ffffff")
        self.lb_mk = tk.Label(self, image=self.img_mk, bg="#ffffff")

        self.tb_tk = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2,
                              border=0, highlightcolor="grey", font=("Times New Roman", 12))
        self.tb_mk = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2,
                              border=0, highlightcolor="grey", font=("Times New Roman", 12), show="*")

        self.cb_show_pass = tk.Checkbutton(self, text="Hiển thị mật khẩu", font=("Comis Sans MS", 14),
                                           bg="#ffffff", activebackground="#ffffff",
                                           activeforeground="#567ff3", variable=self.var_show_password,
                                           command=self.toggle_password)

        self.btn_login = tk.Button(self, text="Đăng Nhập", font=("Comis Sans MS", 12, "bold"),
                                   background="#567ff3", fg="white", border=0, command=self.Go_Admin_And_User)

        self.link_frame = tk.Frame(self, bg="#ffffff")
        self.lb_text = tk.Label(self.link_frame, text="Bạn chưa có tài khoản?", font=("Comis Sans MS", 12), bg="#ffffff")
        self.btn_signup = tk.Button(self.link_frame, text="Sign up", font=("Comis Sans MS", 12),
                                    bg="#ffffff", fg="#567ff3", border=0,
                                    activebackground="#ffffff", activeforeground="#567ff3", command=self.Go_SignUp)

    def toggle_password(self):
        show_char = "" if self.var_show_password.get() else "*"
        self.tb_mk.configure(show=show_char)

    def arrange_widgets(self):
        self.logo_user.grid(row=0, column=0, rowspan=2, columnspan=2, sticky="nsew")
        self.lb_welcome.grid(row=2, column=0, columnspan=2, sticky="nsew")

        self.lb_tk.grid(row=3, column=0, sticky="e", padx=(20, 0))
        self.lb_mk.grid(row=4, column=0, sticky="e", padx=(20, 0))

        self.tb_tk.grid(row=3, column=1, sticky="nsew", padx=(10, 30), pady=20)
        self.tb_mk.grid(row=4, column=1, sticky="nsew", padx=(10, 30), pady=20)

        self.cb_show_pass.grid(row=5, column=1, sticky="w", padx=(10, 30))
        self.btn_login.grid(row=6, column=0, columnspan=2, sticky="nsew", padx=20, pady=10)

        self.link_frame.grid(row=7, column=0, columnspan=2, sticky="nsew")
        self.link_frame.columnconfigure(0, weight=1)
        self.link_frame.columnconfigure(1, weight=1)
        self.lb_text.grid(row=0, column=0, sticky="e", pady=(15, 0))
        self.btn_signup.grid(row=0, column=1, sticky="w", pady=(15, 0))

    def RunFrom(self):
        # khởi tạo ứng dụng tkinter
        self.mainloop()

    def DestroyFrom(self):
        self.destroy()

    def Go_SignUp(self):
        # mở form đăng ký
        self.destroy()
        from source.from_signup import FromSignUp
        from_signup = FromSignUp()
        from_signup.RunFrom()
    
    def Go_Admin_And_User(self):
        username = self.tb_tk.get()
        password = self.tb_mk.get()

        if not username or not password:
            messagebox.showerror("Lỗi đăng nhập", "Vui lòng nhập đầy đủ tên đăng nhập và mật khẩu.")
            return

        # Kiểm tra thông tin đăng nhập
        for user in users:
            if user.username == username and user.password == password:
                if user.is_admin:
                    messagebox.showinfo("Thành công", "Đăng nhập thành công!")
                    # Nếu là admin, mở giao diện quản lý
                    self.destroy()
                    from source.admin_interface import DeliveryManagementSystem
                    admin = DeliveryManagementSystem()
                    admin.RunFrom()
                else:
                    messagebox.showinfo("Thành công", "Đăng nhập thành công!")
                    # Nếu là người dùng, mở giao diện người dùng
                    self.destroy()
                    from source.customer_interface import CustomerInterface
                    user_interface = CustomerInterface(user)
                    user_interface.RunFrom()
                return
        
        # Nếu không tìm thấy người dùng hợp lệ
        messagebox.showerror("Lỗi đăng nhập", "Tên đăng nhập hoặc mật khẩu không đúng!")

    def on_close(self):
        # xác nhận thoát
        confirm = tk.messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn thoát chương trình?")
        if confirm:
            self.destroy()
            sys.exit(0)