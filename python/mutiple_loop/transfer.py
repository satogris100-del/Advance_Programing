
Money = [
     2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000 ]

Exchange_rate = 4100

Amount = [money * Exchange_rate for money in Money if money >= 200000]

print(f"Amount in KHR: {Amount}")