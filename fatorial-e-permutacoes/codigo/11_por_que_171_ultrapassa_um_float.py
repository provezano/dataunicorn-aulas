import math

print(math.factorial(171) > 0)      # True: inteiros do Python não estouram aqui
print(float(math.factorial(170)))   # 7.257415615307999e+306 (último que cabe em float)
# float(math.factorial(171))        # OverflowError: int too large to convert to float
