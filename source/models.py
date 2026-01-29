# Định nghĩa các lớp dữ liệu

# Các trạng thái giao hàng
STATUS = ["Đang giao hàng", "Đã giao hàng", "Đã hủy"]

class User:
    def __init__(self, id, name, username, password, email, phone, is_admin=False):
        self.id = id
        self.name = name
        self.username = username
        self.password = password
        self.email = email
        self.phone = phone
        self.is_admin = is_admin

    def Save_dictionary(self):
        return {
            "id": self.id,
            "name": self.name,
            "username": self.username,
            "password": self.password,
            "email": self.email,
            "phone": self.phone,
            "is_admin": self.is_admin
        }
    
    def get_is_admin(self):
        return self.is_admin
    

class Product:
    def __init__(self, product_id, product_name, product_price, product_quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.product_price = product_price
        self.product_quantity = product_quantity

    def Save_dictionary(self):
        return {
            "product_id": self.product_id,
            "product_name": self.product_name,
            "product_price": self.product_price,
            "product_quantity": self.product_quantity
        }
    
    def get_product_price(self):
        return self.product_price
    

class Order():
    def __init__(self, order_id, user_name, order_creation_date, quantity_delivered, product_name):
        self.order_id = order_id
        self.user_name = user_name
        self.order_creation_date = order_creation_date
        self.quantity_delivered = quantity_delivered
        self.product_name = product_name

    def Save_dictionary(self):
        return {
            "order_id": self.order_id,
            "user_name": self.user_name,
            "order_creation_date": self.order_creation_date,
            "quantity_delivered": self.quantity_delivered,
            "product_name": self.product_name
        }
    
    def total_amount(self, product: Product):
        return self.quantity_delivered * product.get_product_price()


class Delivery:
    def __init__(self, delivery_id, delivery_name, delivery_date, delivery_status = STATUS[0]):
        self.delivery_id = delivery_id
        self.delivery_name = delivery_name
        self.delivery_date = delivery_date
        self.delivery_status = delivery_status

    def Save_dictionary(self):
        return {
            "delivery_id": self.delivery_id,
            "delivery_name": self.delivery_name,
            "delivery_date": self.delivery_date,
            "delivery_status": self.delivery_status
        }