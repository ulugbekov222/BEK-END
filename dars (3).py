









# ism=input('ism kiriting')
# if ism=='ali':
#    print(f'{ism} meni akam')
# elif ism=='vali':
#    print(f'{ism} meni ukam')
# elif ism=='hasan':
#    print(f'{ism} meni sinfdoshim')
# elif ism=='husan':
#    print(f'{ism} meni amakim')
# elif iism=='diyora':
#    print(f'{ism} meni singlim')
# else:
#    print(f'{ism} ni men ')



# a=input('hafta kuni kiriting')
# if a=='dushanba':
#    print(f'{a} ish kuni')
# elif a=='seshanba':
#    print(f'{a} ish kuni')
# elif a=='chorshanba':
#    print(f'{a} ish kuni')
# elif a=='payshanba':
#    print(f'{a} ish kuni')
# elif a=='juma':
#    print(f'{a} ish kuni')
# elif a=='shanba':
#    print(f'{a} dam ol')
# elif a=='yakshanba':
#    print(f'{a} dam ol')
# else:
#    print(f'{a} hafta kun kiriting!!! ')




   

# a=input('telefon raqam kiriting: ')
# if a[4:6]=='99' or a[4:6]=='95':
#    print(f'{a} uzmobile')
# elif a[4:6]=='90':
#    print(f'{a} beeline')
# elif a[4:6]=='93':
#    print(f'{a} ucell')
# elif a[4:6]=='91':
#    print(f'{a} beeline')
# elif a[4:6]=='94':
#    print(f'{a} ucell')
# else:
#    print(f'{a} nomalum operator ')


# parol=input('parol kiriting: ')
# if parol=='admin23' or parol=='admin32' :
#   print('True')
# else :
#   print('False')



# kun=input('bugun qaysi kun: ')
# if kun=='dushanba' or kun=='dushanba':
#     pul=int(input('qancha puliz bor'))
#     if pul>15000:
#        print('welcome ')  
#     else:
        
#       print('qancha puliz bor')  
# else:
#     print('bugun ish kuni emas')



# mashinalar=['matiz','malibu 2 premium TURBO','Cobalt' ]
# if 'damas kalmardagi' in mashinalar:
#     print('mavjud')
# else:
#     print('mavjud emas')

# qidiruvdagilar=['hasan',' husan','diyor']
# ism=input('ism kiriting: ')
# if ism in qidiruvdagilar:
#  print('qidiruvda')
# else:
#  print('oq yol')

# mevalar=['olma','anor','limon']
# mevalar.insert('shaftoli')  .insert() listni ohiriga qoshish
# print(mevalar)

# mevalar=['olma','anor','limon']
# mevalar.append(0,'shaftoli')  .append() listni  qoshish
# print(mevalar) 

# mevalar=['olma','anor','limon']
# del mevalar[1] listni index raqam
#  print(mevalar)

#  mevalar=['olma','anor','limon']
#  mevalar.insert('shaftoli')  .insert() listni ohiriga qoshish
#  print(mevalar)


# qidiruvdagilar=['hasan',' husan','diyor']
# ism=input('ism kiriting: ')
# if ism in qidiruvdagilar:
#     qidiruvdagilar.remove(ism)
# else:
#     qidiruvdagilar.append(ism)

# print(qidiruvdagilar)

# ism=['hasan',' husan','abror','diyor']
# a=input('raqam kiriting: ')

# del ism[a-1]
# print('ism')

# a=int(input('raqam kiriting: '))
# b=int(input('raqam kiriting: '))
# c=int(input('raqam kiriting: '))

# list=[a,b,c]
# print(max(list))

# a=int(input('raqam kiriting: '))
# b=int(input('raqam kiriting: '))
# c=int(input('raqam kiriting: '))
# d=int(input('raqam kiriting: '))

# list=[a,b,c,d]
# print(max(list) - (min(list)))


# a=input('parol kiriting: ')
# if a[0]==a[-1]:
#    print('True')
# else:
#    print('False')

# parol=input('parol kiriting: ')
# if parol=='admin12' or parol=='admin21' :
#    print('True')
# else :
#    print('False')


# a=int(input('nechta kg olma bor: '))
# b=int(input('necha kg dan yashikka solamiz:  '))

# print(f'{guruh} ta guruh va {qoldiq} ta ortib qoladi')

# a=input('1-nuqtani kiriting: ')
# b=input('2-tuqtani kiriting: ')
# if a[-1:]=='a=h':
#    print('kocha oladi')
# else:
#    print('kocha olmaydi')


# a=input('raqam kiriting: ')
# b=input('amal kiriting +,-,*,/: ')
# c=input('raqam kiriting: ')

# if b=='+' :
#    print(f'{a} + {c} = {a+c}')
# elif b=='-':
#    print(f'{a} - {c} = {a+c}')
# elif b=='*':
#    print(f'{a} * {c} = {a+c}')
# elif b=='/':
#    print(f'{a} / {c} = {a+c}')
# else:
#    print('bunday amal yoq')

#.ISALPHA() harflikka teshirad
#.isdigit() raqamlikka tekshiradi

# parol=input('parol kiriting: ')
# if parol[-1].isdigit():
#    print(True)
# else:
#    print(False)

# a=input('faqat matn kirit: ')
# if a.isalpha():
#    print(True)
# else:
#    print(False)

# a=input('faqat raqam kirit: ')
# if a.isdigit():
#    print(True)
# else:
#    print(False)

# a=input('nomer kiriting: ')
# if a[:2].isdigit() and a[2].isalpha() and a[3:6].isdigit() and a[-2].isalpha():
#  print(True)
# else:
#   print(False)

# a=input('nomer kiriting: ')

# if a[:2].isdigit() and a[2].isalpha() and a[3:6].isdigit() and a[-2].isalpha():
#    if a[:2]=='60':
#       print('andijon')
#    elif a[:2]=='40':
#       print('fargona')
#    elif a[:2]=='50':
#       print('namangan')
#    else:
#       print('nomalum viloyat')
# else:
#   print(False)

# talabalar=['aliyeva',husanov',husanova',aliyev','ergashev']
# for i in talabalar:
#     if i[-1]=='a':
#        print(i)

# talabalar=['hasanov 5','husan 4','ali 4','vali 5']
# alochilar=[]
# yaxshi[ ]

# for i in talabalar:
#        if i[-1]=='5':
#             alochilar.append(i)
#        elif i[-1]=='4':
#             yaxshi.append(i)
# print(alochilar)
# print(yaxshi)

# talabalar=['aliyeva','husanov','husanova','aliyev','ergashev']
# s=0
# for i in talabalar:
#     if i[-1]=='a':
#         s=s+1
# print(s)

# a=input('matn kiriting: ')
# b=input('harf kiriting: ')
# s=0
# for i in a :
#     if i==b:
#         s=s+1
# print(s)

# a=input('matn kiriting: ')
# s=0
# for i in a:
#     if i== ' ':
#         s=s+1
# print(s+1)



# for davomi 
# for i in range 
#     print(i)

# for i in range(10, 20):
#         print(i)

# for i in range(10, 20, 2):
#     print(i)

# a=input('matn kiriting: ')
# b=int(input('raqam kiriting: '))
# for i in range(b):
#     print(a)

# a=int(input('raqam kiriting: '))
# for i in range(1,a+1) :
#     print(i)

# s=0
# a=int(input('raqam kiriting: '))
# for i in range(1, a+1):
#     s=s+i
# print(s)

# a=int(input('raqam kiriting: '))
# for i in range(1, a, 2):
#     print(i)

a=int(input('qancha olma olasiz: '))
b=int(input('necha puldan olasiz: '))
for i in range(1, a+1):
    print(f'{i} kg olma {i*b} sum boladi')