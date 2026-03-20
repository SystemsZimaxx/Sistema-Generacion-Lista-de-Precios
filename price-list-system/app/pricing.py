def calculate_price(avcost):
    if avcost is None:
        return None

    if avcost < 50:
        profit = 1.75
    else:
        profit = 2.50

    price = avcost + profit

    return round(price, 2)