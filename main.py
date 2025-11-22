import random
import math

#1-misol
parol = "".join(str(random.randint(0, 9)) for _ in range(6))
print(parol)

#2-misol

n = random.randint(1, 10)
print("Son:", n)
print("Faktorial:", math.factorial(n))

#3-misol
s = "salom dunyo"
print(random.choice(s))

#4-misol
n = random.randint(0, 50)
print("Son:", n)
print("Bo‘linadi" if n % 7 == 0 else "Bo‘linmaydi")

#5-misol

n = random.randint(1, 4)
print("Tanlangan son:", n)

if n == 1:
    print("Bu — birinchi!")
elif n == 2:
    print("Ikkinchi son tanlandi.")
elif n == 3:
    print("Bu uchinchi.")
else:
    print("To‘rtinchi son chiqdi!")
