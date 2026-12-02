t = float(input("Введіть температуру t="))
if t < -10:
    print("сильний мороз")
elif -10 < t < 0:
    print("мороз")
elif 0 < t < 15:
    print("прохолодно")
elif 15 < t < 25:
    print("комфортно")
elif t > 25:
    print("спекотно")
