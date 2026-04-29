
# import math

# def kub(a):
#     return a ** 3

# def prizma(a, b, h):
#     return a * b * h

# def silindr(r, h):
#     return math.pi * r**2 * h

# def konus(r, h):
#     return (1/3) * math.pi * r**2 * h

# def piramida(a, h):
#     return (1/3) * a**2 * h

# def kure(r):
#     return (4/3) * math.pi * r**3

# print(kub)
# print(prizma)
# print(silindr)
# print(konus)
# print(piramida)
# print(kure)


# -----------------------

# import math

# def get_combination(n,r):
#     if n<r:
#         raise ValueError('n>r sertine uygun olmalidir')
#     a=math.factorial(n)
#     diff=math.factorial(r)*math.factorial(n-r)
#     result=a/diff
#     return result
# print(get_combination(6,2))

# import random

# gizli = random.randint(1, 100)
# cehd = 0

# while True:
#     texmin = int(input("Ədədi tap (1-100): "))
#     cehd += 1

#     if texmin < gizli:
#         print("Yuxarı")
#     elif texmin > gizli:
#         print("Aşağı")
#     else:
#         print("Tapdın!", cehd, "cəhdə")

#         if cehd > 10:
#             print("Məğlub oldun")
#         elif cehd<10:
#             print("Qalib oldun")
#         else:
#             print(texmin)

# from datetime import datetime,timedelta

# mesafe_km=588_000_000
# suret_km=90

# vaxt_saat=mesafe_km/suret_km
# vaxt=timedelta(hours=vaxt_saat)

# baslangic=datetime(1026,4,27)
# son=baslangic+vaxt

# print("Chatma vaxt",son)

# from datetime import datetime

# text="Saat 17:00,04.06.2022 tarixinde derse gelsin"

# time_part="17:00"
# date_part="04.06.2022"

# dt=datetime.strptime(date_part+ " " +time_part, 'd%.%m.%Y.%H:%M')

# print(dt)

# from re import split


# data = input("Məlumatı daxil et: ")

# parts = data.split()

# name = parts[0]
# days = int(parts[1])
# time = parts[4]

# hour,minute=time.split('-')
# print(f'ad{name}')
# print(f'gun{days}')
# print(f'saat{hour},deqiqe{minute}')

