from source.from_select import LoadingScreen
from source.data_manager import load_orders, load_deliveries, load_users, load_products
import source.Mylibrary as mylib



if __name__ == "__main__":
    mylib.CrawlProducts(mylib.url)
    load_users()
    load_orders()
    load_deliveries()
    load_products()
    app = LoadingScreen()
    app.mainloop()