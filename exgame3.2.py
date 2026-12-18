class product:
    def __init__(self,name,price,stock):
        self.name=name
        if price>0:
            self.__price=price
        else:
            self.__price=0
        if stock>0:
            self.__stock=stock
        else:
            self.__stock=0

    def show_info(self):
        print(f"商品名:{self.name} 价格:{self.__price}元 库存:{self.__stock}个")

    @property
    def product_price(self):
        return self.__price
    @property
    def product_stock(self):
        return self.__stock

    @product_price.setter
    def product_price(self,new_price):
        if new_price>0:
            self.__price=new_price
        else:
            self.__price=0

    def restock(self,restock_number):
        if restock_number>0:
            self.__stock=self.__stock+restock_number
        else:
            print("进货数必须大于零")
    def sell(self,sell_number):
        if sell_number>0 and sell_number<=self.__stock:
            self.__stock=self.__stock-sell_number
        else:
            print("没那么多货")

class ShoppingCart:
    def __init__(self):
        self.items=[]

    def add_product(self,product,quantity):
        if 0<quantity<=product.product_stock:
            self.items.append({"product":product,
                               "quantity":quantity})
            product.sell(quantity)
        else:
            print("商品数量不足")

    

    def remove_product(self,product_name,quantity):
        for item in self.items:
            product=item["product"]

            if product_name==product:
                if 0<quantity<item["quantity"]:
                    item["quantity"]-=quantity
                    product.restock(quantity)
                elif quantity==item["quantity"]:
                    self.items.remove(item)
                    product.restock(quantity)
                else:
                    print("输入数字错误")
                return
        print("没找到这个商品")

    def show_cart(self):
        sum = 0
        for item in self.items:
            product=item["product"]
            quantity=item["quantity"]
        
            print(f"商品:{product.name} 单价:{product.product_price}元 数量:{quantity}个 小计:{product.product_price*quantity}元")
            sum+=product.product_price*quantity

        print(f"总计:{sum}")

Apple=product("Apple",2,100)
Laptop=product("Laptop",1000,20)
Book=product("Book",30,50)
cart1=ShoppingCart()
cart1.add_product(Apple,5)
cart1.add_product(Laptop,1)
cart1.add_product(Book,3)
cart1.show_cart()
cart1.remove_product(Book,3)
cart1.show_cart()
cart1.add_product(Laptop,20)
