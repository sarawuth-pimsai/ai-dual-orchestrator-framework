def shipping_fee(weight_kg, express=False):
    """Rules: weight<=1 -> 30; 1<weight<=5 -> 50; >5 -> 90; express adds 40."""
    if weight_kg < 1:
        fee = 30
    elif weight_kg <= 5:
        fee = 50
    else:
        fee = 90
    if express:
        fee += 40
    return fee
