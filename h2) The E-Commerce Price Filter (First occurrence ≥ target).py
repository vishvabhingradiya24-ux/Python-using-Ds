laptop_prices = [25000, 35000, 48000, 52000, 65000, 80000]
target_price = 50000

low = 0
high = len(laptop_prices) - 1
index = -1

while low <= high:
    mid = (low + high) // 2
    
    if laptop_prices[mid] >= target_price:
        index = mid
        high = mid - 1
    else:
        low = mid + 1

if index != -1:
    print(f"Index: {index}, Price: {laptop_prices[index]}")
else:
    print("Not found") 