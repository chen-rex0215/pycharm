import pandas as pd

data = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data)

index_labels = ['Apple', 'Banana', 'Orange', 'Mango', 'Grape', 'Peach', 'Melon']
stock2 = pd.Series(data, index=index_labels)

stock3 = stock2.to_dict()

print("stock1")
print(stock1)
print("-" * 30)

print("stock2")
print(stock2)
print("-" * 30)

print("stock3")
print(stock3)
print("-" * 30)

print("Banana 的庫存值:", stock2['Banana'])
print("缺失值數量:", sum(stock2.isna()))

stock2.to_csv('0520_stock1.csv', header=['Stock'])