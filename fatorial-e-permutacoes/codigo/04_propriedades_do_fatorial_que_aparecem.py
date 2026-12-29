import math

# Jeito ingênuo: calcula dois números de mais de 2.500 dígitos à toa
# math.factorial(1000) / math.factorial(998)  -> 999000.0 (decimal, e lento à toa)
# math.factorial(1000) * 1.0                  -> OverflowError (grande demais para decimal)

# Jeito certo: corta 998! no numerador e no denominador -> sobra só 1000 * 999
print(1000 * 999)          # 999000 (instantâneo)
print(math.perm(1000, 2))  # 999000 (função nativa do Python para n! / (n - k)!)
