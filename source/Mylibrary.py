import re
from tkinter import messagebox
import requests
from bs4 import BeautifulSoup 
import source.data_manager as data_manager
import source.models as models

url = "https://dienmaycholon.com/"

def check_ho_ten(name: str) -> bool:
    pattern = r"^[A-Za-zÀ-ỹ\s]+$"
    if not re.match(pattern, name.strip()):
        messagebox.showerror("Lỗi Họ Tên", "Họ tên chỉ được chứa chữ cái và khoảng trắng.")
        return False
    return True

def check_username(username: str, existing_usernames: list) -> bool:
    if not username:
        messagebox.showerror("Lỗi Username", "Username không được để trống.")
        return False
    if len(username) < 3 or len(username) > 20:
        messagebox.showerror("Lỗi Username", "Username phải từ 3 đến 20 ký tự.")
        return False
    pattern = r"^\w+$"
    if not re.match(pattern, username):
        messagebox.showerror("Lỗi Username", "Username chỉ được chứa chữ cái, số và dấu gạch dưới.")
        return False
    
    for user in existing_usernames:
        if user.username.lower() == username.lower():
            messagebox.showerror("Lỗi Username", "Username đã tồn tại. Vui lòng chọn username khác.")
            return False
    return True

def check_password(password: str) -> bool:
    if len(password) < 8:
        messagebox.showerror("Lỗi Mật Khẩu", "Mật khẩu phải có ít nhất 8 ký tự.")
        return False
    if not re.search(r"[A-Z]", password):
        messagebox.showerror("Lỗi Mật Khẩu", "Mật khẩu phải chứa ít nhất 1 chữ cái hoa.")
        return False
    if not re.search(r"[a-z]", password):
        messagebox.showerror("Lỗi Mật Khẩu", "Mật khẩu phải chứa ít nhất 1 chữ cái thường.")
        return False
    if not re.search(r"\d", password):
        messagebox.showerror("Lỗi Mật Khẩu", "Mật khẩu phải chứa ít nhất 1 chữ số.")
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        messagebox.showerror("Lỗi Mật Khẩu", "Mật khẩu phải chứa ít nhất 1 ký tự đặc biệt.")
        return False
    return True

def check_repassword(password: str, repassword: str) -> bool:
    if password != repassword:
        messagebox.showerror("Lỗi Nhập Lại Mật Khẩu", "Mật khẩu nhập lại không khớp.")
        return False
    return True

def check_phone(phone: str) -> bool:
    pattern = r"^0\d{9,10}$"
    if not re.match(pattern, phone):
        messagebox.showerror("Lỗi Số Điện Thoại", "Số điện thoại không hợp lệ. Phải bắt đầu bằng số 0 và có 10 hoặc 11 chữ số.")
        return False
    return True

def check_email(email: str) -> bool:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(pattern, email):
        messagebox.showerror("Lỗi Email", "Địa chỉ email không hợp lệ.")
        return False
    return True

def generate_random_id() -> str:
    import random
    import string
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(8))


def chuyen_gia_tien(gia_str):
    # Loại bỏ dấu chấm và ký tự 'đ', sau đó chuyển sang float
    gia_str = gia_str.replace('.', '').replace('đ', '').strip()
    try:
        return float(gia_str)
    except ValueError:
        return None

def CrawlProducts(url):
        response = requests.get(url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
        else:
            print("Không thể truy cập trang web")
        content_tags = soup.find_all(class_="product")

        
        i = 1
        for content_tag in content_tags:
            
            if i == 20:
                break
            name_tag = content_tag.find('h3', class_="name_pro")
            price_block = content_tag.find('div', class_="discount")

            if name_tag and name_tag.find('span'):
                name = name_tag.find('span').text.strip()
            else:
                name = "Không rõ tên"

            if price_block and price_block.find('span', class_="price_market"):
                price = price_block.find('span', class_="price_market").text.strip()
            else:
                price = "10.000.000đ"


            product = models.Product(
                product_id=generate_random_id(),
                product_name=name,
                product_quantity=50,
                product_price=chuyen_gia_tien(price)
            )
            data_manager.products.append(product)
            i += 1
        data_manager.save_products()


    