#1
# sm=150
# print(f"{sm / 100 }metr")

# #2
# tonna=1500
# print(f"{tonna / 1000} tonna")

# #3
# Kb=1024
# print(f"{Kb / 1024}  bayt")

# #4
# A=23
# b=5
# print(f"{A / b}")

# #5
# A=21
# b=5
# print(f"{A % b}")

#6
# plan= 45
# plana = plan // 10
# planas = plan % 10
# print(plana)
# print(planas)

# #7
# sal = 20
# print((sal // 10) + (sal % 10))

#8
# ml = 45
# print((ml % 10) * 10 + (ml // 10))

# #9
# mol = 123
# print(mol // 100)

# #10
# osa = 123
# print(osa % 10)          
# print((osa // 10) % 10)  

# #11
# alam = 123
# print((alam // 100) + ((alam // 10) % 10) + (alam % 10))

# #12
# joja = 123
# a = joja // 100
# b = (joja // 10) % 10
# c = joja % 10
# print(c * 100 + b * 10 + a)

# #13
# salla = 123
# print((salla % 100) * 10 + (salla // 100))

# #14
# kalla = 123
# print((kalla % 10) * 100 + (kalla // 10))

# #15
# son = 123
# a = son // 100
# b = (son // 10) % 10
# c = son % 10
# print(b * 100 + a * 10 + c)

# #16
# alla = 123
# a = alla // 100
# b = (alla // 10) % 10
# c = alla % 10
# print(a * 100 + c * 10 + b)
# #17
# shash = 1543
# print((shash // 100) % 10)

# #18
# laqma = 1543
# print((laqma // 1000) % 10)

# #19
# qil = 3700
# print(qil // 60)

# #20
# mll = 3700
# print(mll // 3600)

#21
# van = 3700
# print(van // 60)
# print(van % 60)

#22
# N = 7807
# soat = N // 3600
# qolgan = N % 3600
# print(soat, qolgan,)

#23
# N = 7384
# soat = N // 3600
# minut = (N % 3600) // 60
# sekund = N % 60
# print(soat)
# print(minut)
# print(sekund)
#24
# K = 7
# hafta_kuni = K % 7
# print(hafta_kuni) 
# # #25
# #1-yanvar payshanba bo‘lsa:
# K = 100
# hafta_kuni = (K + 3) % 7
# print(hafta_kuni)
# #26
# #1-yanvar seshanba bo‘lsa:
# K = 100
# hafta_kuni = (K + 1) % 7
# print(hafta_kuni)
# #27
# #1-yanvar yakshanba bo‘lsa:
# K = 100
# hafta_kuni = K % 7
# print(hafta_kuni)
# #28
# # 1-yanvar juma bo‘lsa
# K = 100
# N = 5  
# hafta_kuni = ((K + N - 2) % 7) + 1
# print(hafta_kuni)
#29
# A = 15
# B = 10
# C = 4

# kvadrat_soni = (A // C) * (B // C)
# qolgan_yuza = A * B - kvadrat_soni * C * C
# print(kvadrat_soni)    
# print(qolgan_yuza)      
#30
# yil = 2012
# print(yil // 100 + 1)

#@#@#@#@#@#@#@#@#@#@#@#@#@#@#

#1
# A = 5
# B = -9
# C = A + B
# print(A + B)
# print(abs(C))
#2
# a=20
# b=10
# print((a+b)/2)
#3
# R = 10
# p = 3.14
# L=2*p*R 
# S=p*R**2
# print(L)
# print(S)
#4
# A = 20
# B = 15
# S=A*B
# P=2*(A+B)
# print(S)
# print(P)
#5
# a = 20
# S = a**2
# print(S)
#6
# a=20
# b=15
# c=10
# V=a*b*c
# S=2*(a*b+b*c+a*c)
# print(V)
# print(S)

#if else elif@#@#@#@#@#@#@#@#@#@#@#$
#1
# salla = 19
# if salla > 0:
#    salla += 1
# else:
#    print("Manfiy")
# print(salla)

#2
# salla = 19
# if salla > 0:
#    salla += 1
# elif salla < 0:
#    salla -= 2
# else:
#    print("Manfiy")
# print(salla)
#3
# salla = 954685
# if salla > 0:
#    salla += 1
# elif salla < 0:
#    salla -= 2
# elif salla == 0:
#    salla = 10
# else:
#    print("Manfiy")
# print(salla)
#4
# count=0
# so1=12
# so2=304
# so3 = -930
# if so1 > 0:
#    count+= 1
# else:
#    pass
# if so2 > 0:
#    count+= 1
# else:
#    pass
# if so3 > 0:
#    count+= 1
# else:
#    pass
#5
# a =-192
# b =493
# c =23
# musbat = 0
# manfiy = 0
# if a > 0:
#     musbat += 1
# else:
#   pass
# if a < 0:
#     manfiy += 1
# else:
#   pass
# if b > 0:
#     musbat += 1
# else:
#   pass
# if b < 0:
#     manfiy += 1
# else:
#   pass
# if c > 0:
#     musbat += 1
# else:
#   pass
# if c < 0:
#     manfiy += 1
# else:
#   pass
# print(musbat)
# print(manfiy)
# #6
# a = 15
# b = 19
# if a > b:
#   print(a)
# else:
#   print(b)
# #7
# a = 15
# b = 19
# if a < b:
#   print(a)
# else:
#   print(b)
# #8
# a = 17
# b = 18
# if a > b:
#     print(a, b)
# else:
#   print(b, a)
#9
# a = 34
# b = 21
# if a > b:
#     a, b = b, a
# print(a, b)
#10
# a = 12
# b = 4
# if a==b:
#     a=0
#     b=0
# else:
#    a, b = a + b, a + b
# print(a)
# print(b)

#12
# a=26
# b=90
# c=78
# if a < c:
#    print(a)
# elif b < a:
#    print(b)
# elif c < b:
#    print(c)
# else:
#    pass
#12
# 10
a = 26
b = 2372
print(a+b)

#@3232#@@#@#@#@#@#@#@#@#@#@#@#@#

# matn = "nima gap"

# i = 0
# unli = 0
# undosh = 0

# while i < len(matn):
#     h = matn[i]
#     if h in "aeiou":
#         unli += 1
#     elif h.isalpha():
#         undosh += 1
#     i += 1

# print(unli)
# print(undosh)