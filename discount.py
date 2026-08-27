price  = float(input("Укажите цену товара:"))
discount = int(input("Процент скидки на товар:"))

price_dsc  = price - price * discount/100

print(f"Цена {price} со скидкой {discount}% будет {price_dsc}")