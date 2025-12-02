# 11
a = [2, 4, 6]
b = [3, 5, 7]

kopaytma = list(map(lambda x, y: x * y, a, b))
print(kopaytma)

# 12
matnlar = ["salom123", "he!!llo", "py99thon"]

faqat_harf = list(map(lambda s: "".join(filter(str.isalpha, s)), matnlar))
print(faqat_harf)

# 13
sonlar = [2, 3, 4, 5]
n = 3

darajalar = list(map(lambda x: x**n, sonlar))
print(darajalar)
