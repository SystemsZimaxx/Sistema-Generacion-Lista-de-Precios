def calculate_price(avcost, profit_below_50, profit_50_or_more):
    if avcost is None:
        return None

    if avcost < 50:
        profit = profit_below_50
    else:
        profit = profit_50_or_more

    price = avcost + profit
    return round(price, 2)