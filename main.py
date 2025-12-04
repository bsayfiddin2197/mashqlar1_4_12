# 1
roy = [1, 2, 3, 4, 5]
kvadrat = list(map(lambda x: x ** 2, roy))
print(kvadrat)

# 2
roy = ["SayFiddIn"]
katta = list(map(lambda x: x.upper(), roy))
print(katta)

# 3
roy = [2, 3, 4, 5, 6]
kop = list(map(lambda x: x * 2, roy))
print(kop)

# 4
roy = ["royhat"]
uzun = list(map(lambda x: len(x), roy))
print(uzun)

# 5
roy1, roy2 = ["royxat1"], ["royxat2"]
yig = list(map(lambda x, y: x + y, roy1, roy2))
print(yig)
