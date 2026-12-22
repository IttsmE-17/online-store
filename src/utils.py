def calculate_total(prices: list[int]) -> int:
    result = 0
    for price in prices:
        result += price
    return result

def get_average(prices: list[int]) -> float:
    return calculate_total(prices) / len(prices)