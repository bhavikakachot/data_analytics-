def get_delivery_charge(amount, city='Ahmedabad'):
    if city == 'Ahmedabad':
        return 0
    else:
        return 50

result=get_delivery_charge(50)
print(result)