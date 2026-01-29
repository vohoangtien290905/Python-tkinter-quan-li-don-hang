import os
import json
from source.models import User, Product, Order, Delivery, STATUS

# Biến toàn cục
users = []
orders = []
deliveries = []
products = []
directory = "data/"

# Đường dẫn file
path_users = "data/users.json"
path_orders = "data/orders.json"
path_deliveries = "data/deliveries.json"
path_products = "data/products.json"

def load_directory():
    load_users()
    load_orders()
    load_deliveries()
    load_products()
    clean_duplicate_data()  # Dọn dẹp dữ liệu trùng lặp khi khởi động

def load_users():
    # global users
    # users = []  # Xóa dữ liệu cũ trước khi tải
    try:
        with open(path_users, "r", encoding="utf-8") as file:
            data = json.load(file)
            for user in data:
                users.append(User(
                    user["id"],
                    user["name"],
                    user["username"],
                    user["password"],
                    user["email"],
                    user["phone"],
                    user["is_admin"]
                ))
    except FileNotFoundError:
        print(f"File {path_users} not found.")

def load_orders():
    # global orders
    # orders = []  # Xóa dữ liệu cũ trước khi tải
    try:
        with open(path_orders, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not data:
                return
            else:
                for order in data:
                    orders.append(Order(
                        order["order_id"],
                        order["user_name"],
                        order["order_creation_date"],
                        order["quantity_delivered"],
                        order["product_name"]
                    ))
    except FileNotFoundError:
        print(f"File {path_orders} not found.")

def load_deliveries():
    # global deliveries
    # deliveries = []  # Xóa dữ liệu cũ trước khi tải
    try:
        with open(path_deliveries, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not data:
                return
            else:
                for delivery in data:
                    deliveries.append(Delivery(
                        delivery["delivery_id"],
                        delivery["delivery_name"],
                        delivery["delivery_date"],
                        delivery["delivery_status"]
                    ))
    except FileNotFoundError:
        print(f"File {path_deliveries} not found.")

def load_products():
    try:
        with open(path_products, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not data:
                return
            else:
                for product in data:
                    products.append(Product(
                        product["product_id"],
                        product["product_name"],
                        product["product_price"],
                        product["product_quantity"]
                    ))
    except FileNotFoundError:
           print(f"File {path_products} not found.")

def save_users():
    with open(path_users, "w", encoding="utf-8") as file:
        json.dump([user.Save_dictionary() for user in users], file, ensure_ascii=False, indent=4)

def save_orders():
    with open(path_orders, "w", encoding="utf-8") as file:
        json.dump([order.Save_dictionary() for order in orders], file, ensure_ascii=False, indent=4)

def save_deliveries():
    with open(path_deliveries, "w", encoding="utf-8") as file:
        json.dump([delivery.Save_dictionary() for delivery in deliveries], file, ensure_ascii=False, indent=4)

def save_products():
    with open(path_products, "w", encoding="utf-8") as file:
        json.dump([product.Save_dictionary() for product in products], file, ensure_ascii=False, indent=4)

def save_all():
    save_users()
    save_orders()
    save_deliveries()
    save_products()

def clean_duplicate_data():
    """Dọn dẹp dữ liệu trùng lặp trong orders và deliveries"""
    global orders, deliveries
    try:
        # Dọn dẹp orders
        unique_orders = []
        seen_order_ids = set()
        
        for order in orders:
            if order.order_id not in seen_order_ids:
                seen_order_ids.add(order.order_id)
                unique_orders.append(order)
        
        
        orders = unique_orders
        
        # Dọn dẹp deliveries
        unique_deliveries = []
        seen_delivery_ids = set()
        
        for delivery in deliveries:
            if delivery.delivery_id not in seen_delivery_ids:
                seen_delivery_ids.add(delivery.delivery_id)
                unique_deliveries.append(delivery)
        
        deliveries = unique_deliveries
        
        # Lưu lại
        save_orders()
        save_deliveries()
        
        # Dọn dẹp user_orders
        user_orders_dir = os.path.join(directory, "user_orders")
        if os.path.exists(user_orders_dir):
            for filename in os.listdir(user_orders_dir):
                if filename.endswith("_orders.json"):
                    file_path = os.path.join(user_orders_dir, filename)
                    
                    # Đọc dữ liệu
                    with open(file_path, "r", encoding="utf-8") as f:
                        try:
                            user_orders = json.load(f)
                            
                            # Loại bỏ trùng lặp
                            unique_user_orders = []
                            seen_order_ids = set()
                            
                            for order in user_orders:
                                if order.get("order_id") not in seen_order_ids:
                                    seen_order_ids.add(order.get("order_id"))
                                    unique_user_orders.append(order)
                            
                            # Lưu lại file
                            with open(file_path, "w", encoding="utf-8") as f_write:
                                json.dump(unique_user_orders, f_write, ensure_ascii=False, indent=4)
                        except json.JSONDecodeError:
                            continue
        
        print("Đã dọn dẹp dữ liệu trùng lặp thành công")
        return True
    except Exception as e:
        print(f"Lỗi khi dọn dẹp dữ liệu trùng lặp: {str(e)}")
        return False

def check_order_exists(order_id):
    """Kiểm tra xem đơn hàng đã tồn tại chưa"""
    for order in orders:
        if order.order_id == order_id:
            return True
    return False

def check_delivery_exists(delivery_id):
    """Kiểm tra xem giao hàng đã tồn tại chưa"""
    for delivery in deliveries:
        if delivery.delivery_id == delivery_id:
            return True
    return False

def add_order(order):
    """Thêm đơn hàng mới nếu chưa tồn tại"""
    if not check_order_exists(order.order_id):
        orders.append(order)
        save_orders()
        return True
    return False

def add_delivery(delivery):
    """Thêm giao hàng mới nếu chưa tồn tại"""
    if not check_delivery_exists(delivery.delivery_id):
        deliveries.append(delivery)
        save_deliveries()
        return True
    return False