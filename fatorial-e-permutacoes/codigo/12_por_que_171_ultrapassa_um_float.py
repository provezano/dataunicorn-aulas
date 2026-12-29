import math

print(f"ln(10000!) = {math.lgamma(10_000 + 1):.2f}")  # 82108.93 (sem overflow)
print("C(200, 3) =", math.comb(200, 3))               # 1313400 (exato em int)
