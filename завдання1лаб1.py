from math import *
x = float(input("Введіть занчення x="))
if x > 1:
    y = x**3
    print(f"Значення функції y= {y}")
else:
    y = sin(x + 1)
    print(f"Значення функції y= {y}")
