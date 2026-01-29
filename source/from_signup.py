import tkinter as tk
import sys
from PIL import Image, ImageTk
from source.from_login import FromLogin
from source.data_manager import load_directory
import source.data_manager as data_manager
from source.Mylibrary import check_ho_ten, check_username, check_password, check_repassword, check_phone, check_email, generate_random_id
from tkinter import messagebox
from source.models import User

class FromSignUp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Form Sign up")
        self.config(bg="#ffffff")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1, minsize=400)
        for i in range(11):
            self.rowconfigure(i, weight=1, minsize=50)
        self.rowconfigure(11, weight=1, minsize=75)

        self.var_show_password = tk.IntVar()

        self.load_images()
        self.create_widgets()
        self.arrange_widgets()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def load_images(self):
        self.img_add_account = ImageTk.PhotoImage(Image.open("image/sign-up.png").resize((100, 100)))
        self.img_tk = ImageTk.PhotoImage(Image.open("image/account.png").resize((25, 25)))
        self.img_mk = ImageTk.PhotoImage(Image.open("image/padlock.png").resize((25, 25)))
        self.img_email = ImageTk.PhotoImage(Image.open("image/email.png").resize((25, 25)))
        self.img_phone = ImageTk.PhotoImage(Image.open("image/phone-call.png").resize((25, 25)))

    def create_widgets(self):
        self.lb_logo = tk.Label(self, image=self.img_add_account, bg="#ffffff")
        self.lb_welcome = tk.Label(self, text="WELCOME SIGN UP", font=("Times New Roman", 18, "bold"),
                                   bg="#ffffff", foreground="black")
        
        self.lb_name = tk.Label(self, text="Họ tên", font=("Times New Roman", 12), bg="#ffffff")
        self.lb_tk = tk.Label(self, image=self.img_tk, bg="#ffffff")
        self.lb_email = tk.Label(self, image=self.img_email, bg="#ffffff")
        self.lb_mk = tk.Label(self, image=self.img_mk, bg="#ffffff")
        self.lb_re_enter_password = tk.Label(self, image=self.img_mk, bg="#ffffff")
        self.lb_phone = tk.Label(self, image=self.img_phone, bg="#ffffff")

        self.tb_name = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                                highlightcolor="grey", font=("Times New Roman", 12))
        self.tb_tk = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                              highlightcolor="grey", font=("Times New Roman", 12))
        self.tb_email = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                                 highlightcolor="grey", font=("Times New Roman", 12))
        self.tb_mk = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                              highlightcolor="grey", font=("Times New Roman", 12), show="*")
        self.tb_re_enter_password = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                                             highlightcolor="grey", font=("Times New Roman", 12), show="*")
        self.tb_phone = tk.Entry(self, highlightbackground="#eaeaea", highlightthickness=2, border=0,
                                 highlightcolor="grey", font=("Times New Roman", 12))

        self.cb_show_pass = tk.Checkbutton(self, text="Hiển thị mật khẩu", bg="#ffffff", variable=self.var_show_password,
                                           font=("Times New Roman", 12), activebackground="#ffffff",
                                           onvalue=1, offvalue=0, command=self.toggle_password)

        self.btn_sign_up = tk.Button(self, text="Đăng Ký", bg="#70bd6b", fg="white",
                                     activebackground="#70bd6b", activeforeground="white",
                                     border=0, font=("Times New Roman", 14, "bold"), command=self.dang_ky)

        self.link_frame = tk.Frame(self, bg="#ffffff")
        self.lb_text = tk.Label(self.link_frame, text="Bạn đã có tài khoản?", bg="#ffffff", font=("Comis Sans MS", 12))
        self.btn_sign_in = tk.Button(self.link_frame, text="Sign in", bg="#ffffff", font=("Comis Sans MS", 12),
                                     fg="#567ff3", border=0, activebackground="#ffffff", activeforeground="#567ff3", command=self.Go_BackLogin)

    def toggle_password(self):
        show_char = "" if self.var_show_password.get() else "*"
        self.tb_mk.configure(show=show_char)
        self.tb_re_enter_password.configure(show=show_char)

    def arrange_widgets(self):
        self.lb_logo.grid(row=0, column=0, rowspan=2, columnspan=2, sticky="nsew")
        self.lb_welcome.grid(row=2, column=0, columnspan=2, sticky="nsew")

        self.lb_name.grid(row=3, column=0, sticky="nsew", padx=(30, 5))
        self.lb_tk.grid(row=4, column=0, sticky="nsew", padx=(30, 5))
        self.lb_email.grid(row=5, column=0, sticky="nsew", padx=(30, 5))
        self.lb_mk.grid(row=6, column=0, sticky="nsew", padx=(30, 5))
        self.lb_re_enter_password.grid(row=7, column=0, sticky="nsew", padx=(30, 5))
        self.lb_phone.grid(row=8, column=0, sticky="nsew", padx=(30, 5))

        self.tb_name.grid(row=3, column=1, sticky="nsew", padx=(10, 30), pady=5)
        self.tb_tk.grid(row=4, column=1, sticky="nsew", padx=(10, 30), pady=5)
        self.tb_email.grid(row=5, column=1, sticky="nsew", padx=(10, 30), pady=5)
        self.tb_mk.grid(row=6, column=1, sticky="nsew", padx=(10, 30), pady=5)
        self.tb_re_enter_password.grid(row=7, column=1, sticky="nsew", padx=(10, 30), pady=5)
        self.tb_phone.grid(row=8, column=1, sticky="nsew", padx=(10, 30), pady=5)

        self.cb_show_pass.grid(row=9, column=1, sticky="w")
        self.btn_sign_up.grid(row=10, column=0, columnspan=2, sticky="nsew", padx=30)

        self.link_frame.grid(row=11, column=0, columnspan=2, sticky="nsew")
        self.link_frame.columnconfigure(0, weight=1)
        self.link_frame.columnconfigure(1, weight=1)
        self.lb_text.grid(row=0, column=0, sticky="e", pady=(20, 10))
        self.btn_sign_in.grid(row=0, column=1, sticky="w", pady=(20, 10))

    def Go_BackLogin(self):
        # quay lại form đăng nhập
        self.destroy()
        from_login = FromLogin()
        from_login.RunFrom()

    def RunFrom(self):
        # chạy form
        self.mainloop()
    
    def DestroyFrom(self):
        # hủy form hiện tại
        self.destroy()

    def on_close(self):
        # xác nhận thoát
        confirm = tk.messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn thoát chương trình?")
        if confirm:
            self.destroy()
            sys.exit(0)

    def dang_ky(self):
        ho_ten = self.tb_name.get()
        username = self.tb_tk.get()
        password = self.tb_mk.get()
        repassword = self.tb_re_enter_password.get()
        phone = self.tb_phone.get()
        email = self.tb_email.get()
        check = True

        if ho_ten == "" or username == "" or password == "" or repassword == "" or phone == "" or email == "":
            messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin.")
            check = False
            
        elif not check_ho_ten(ho_ten):
            check = False
            
        elif not check_username(username, data_manager.users):
            check = False
            
        elif not check_password(password):
            check = False
            
        elif not check_repassword(password, repassword):
            check = False
            
        elif not check_phone(phone):
            check = False
            
        elif not check_email(email):
            check = False
            
        if check:
            messagebox.showinfo("Thành công", "Đăng ký thành công!")
            user = User(
                id= generate_random_id(),
                name=ho_ten,
                username=username,
                password=password,
                email=email,
                phone=phone
            )
            data_manager.users.append(user)
            data_manager.save_users()
            self.tb_name.delete(0, tk.END)
            self.tb_tk.delete(0, tk.END)
            self.tb_mk.delete(0, tk.END)
            self.tb_re_enter_password.delete(0, tk.END)
            self.tb_phone.delete(0, tk.END)
            self.tb_email.delete(0, tk.END)
            self.tb_name.focus()
