import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from source.from_login import FromLogin

class LoadingScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Đang tải...")
        self.geometry("700x500+100+100")
        self.configure(bg="grey") 
        self.overrideredirect(True)

        # Khung chính
        main_frame = tk.Frame(self, bg="grey")
        main_frame.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Cấu hình 5 dòng và 2 cột
        for i in range(5):
            main_frame.rowconfigure(i, weight=1, minsize=100)
        for j in range(2):
            main_frame.columnconfigure(j, weight=1, minsize=250)

        # Dòng 0: Logo góc trên phải
        try:
            img = Image.open("image/logo.png")
            img = img.resize((75, 75), Image.LANCZOS)
            logo_photo = ImageTk.PhotoImage(img)
            logo_label = tk.Label(main_frame, image=logo_photo, bg="grey")
            logo_label.image = logo_photo
            logo_label.grid(row=0, column=1, padx=10, pady=10, sticky="ne")
        except Exception as e:
            print(f"Lỗi khi tải logo: {e}")

        # Dòng 1: Tiêu đề ứng dụng
        title_label = tk.Label(
            main_frame,
            text="Ứng dụng Quản Lý Đơn Hàng và Giao Hàng",
            font=("Arial", 20, "bold"),
            fg="#1e3d59", bg="grey"
        )
        title_label.grid(row=1, column=0, columnspan=2, pady=(10, 5), sticky="n")

        # Dòng 2: Ảnh welcome
        try:
            welcome_img = Image.open("image/welcome.png")
            welcome_img = welcome_img.resize((400, 200), Image.LANCZOS)
            welcome_photo = ImageTk.PhotoImage(welcome_img)
            welcome_label = tk.Label(main_frame, image=welcome_photo, bg="grey")
            welcome_label.image = welcome_photo
            welcome_label.grid(row=2, column=0, columnspan=2, pady=5)
        except Exception as e:
            print(f"Lỗi khi tải ảnh welcome: {e}")

        # Dòng 3: Nhãn loading
        self.loading_label = tk.Label(
            main_frame,
            text="Loading... 0%",
            font=("Arial", 14),
            fg="#34495e", bg="grey"
        )
        self.loading_label.grid(row=3, column=0, columnspan=2, pady=(0, 5), sticky="s")

        # Dòng 4: ProgressBar
        style = ttk.Style()
        style.theme_use("default")
        style.configure("TProgressbar",
                        thickness=20,
                        troughcolor="#dfe6e9",
                        background="#3498db",
                        bordercolor="#bdc3c7",
                        lightcolor="#3498db",
                        darkcolor="#2980b9")

        self.progress = ttk.Progressbar(main_frame, orient="horizontal", mode="determinate", length=350)
        self.progress.grid(row=4, column=0, columnspan=2, pady=(10, 20))
        self.progress["value"] = 0
        self.progress["maximum"] = 100

        self.loading_value = 0
        self.increment_loading()

    def increment_loading(self):
        if self.loading_value <= 100:
            self.progress["value"] = self.loading_value
            self.loading_label.config(text=f"Loading... {self.loading_value}%")
            self.loading_value += 1
            self.after(40, self.increment_loading)
        else:
            self.destroy()
            app = FromLogin()
            app.mainloop()