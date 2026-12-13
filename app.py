def calculate_bill(price,quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative.")
    
    total_bill = price * quantity
    return total_bill

def customer(age):
    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"


