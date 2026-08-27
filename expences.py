food_expence = float(input("Укажите траты на еду:"))
transport_expence = float(input("Укажите траты на транспорт:"))
entertaime_expence = float(input("Укажите траты на развлечения:"))

summ_expence = food_expence + transport_expence + entertaime_expence
average_expence = summ_expence / 3

print(f"Общая сумма: {summ_expence:.2f}")
print(f"Среднее: {average_expence:.2f}")