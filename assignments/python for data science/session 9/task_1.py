def calculate_final_price(price, discount_rate):
    return price * (1 - discount_rate)
result=calculate_final_price(20000,5)
print(result)