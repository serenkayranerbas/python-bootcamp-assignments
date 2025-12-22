product_price=float(input("Enter product price : "))
product_discount=float(input("Enter discount(%)  : "))

discount=product_price * (product_discount/100)
new_price=product_price-discount
print("---Product---")
print(f"Product Price : {product_price} TL")
print(f"Discount : {product_discount} TL")
print(f"Discount : -{discount}")
print(f"New Price : {new_price}")