# a = """Lorem ipsum dolor sit amet,
# consectetur " adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et ' dolore magna aliqua."""

# b = ""
# c = ''

# # types of cutting
# cut_string = a[6:11]  #1
# print(cut_string)

# cut_string = a[6:]    #2
# print(cut_string)

# cut_string = a[:11]   #3
# print(cut_string)

# cut_string = a[6:11:2]  #4
# print(cut_string)

# cut_string = a[-1]    #5
# print(cut_string)


# # Erkak va ayolligi aniqlansin
# # telefon raqam olinadi va qaysi kompaniya ligi topilishi kerak

# "Saijdjalol Turakhujaev"
# "Roziya Qoziboyeva"

# "998916103646"

# # phone = input("Tel +")
# # code = phone[3:5]

# # if code == in "50,78,93,94":
# #     print("Ucell")
# # elif code in "91,90":
# #     print("BEELINE")
# # elif code in "99,95":
# #     print("Uzmobille")
# # else:
# #     print("Unknown company")


# num = int(input("Raqam -> "))
# if num % 3 == 0 and num % 5 == 0:
#     print("FIZZBUZZ")
# elif num % 3 == 0:
#     print("FIZZ")
# elif num % 5 == 0:
#     print("BUZZ")
# else:
#     print("Unkown error")


# # O'zgarmas ,tartibli
# name = "Python"
# # name[0:2] = "tyot"

# print(name.upper()) # Katta harfga o'girib beradi 
# print(name.lower()) # Kichik harfga o'girib beradi

# print(name.strip()) # Bo'sh joylarni olib tashlaydi Ikki tomonidan 

water = "Pepsi few fywdw"
print(water.lower())
print(water)

print(water.lower())  # kichigina qberadiй2
print(water.index("p"))  # indexni topadi topomasa error
print(water.find("si"))  # indexni topadi topomasa -1 qaytaradi
print(water.count("p"))  # ichida bergan narsani sanab beradi

print(water.startswith("Pep"))  # shu bn boshlanishini tekshiradi
print(water.endswith("si"))  # shu bn tugashini tekshiradi
print(water.capitalize())  # boshidagi bitta harfni katta qberadi
print(water.title())  # Har bir prober beilgandan keyingi harfni katta qberadi

print(water.upper())  # hammasini katta qberadi
print(water.lower())  # hammasini kichik qberadi
print(water.istitle()) 
print(water.islower())

book = "       Tushda korgan umlar       "

print(book.isdigit())  # tarkibi raqamdan tashkil topgan bo‘lsa true qaytaradi
print(book.isalpha())  # tarkibi harflardan tashkil topgan bo‘lsa true qaytaradi
print(book.strip())  # ikkala tarafdan bo‘shliqni olib tashlaydi
print(book.split(" "))  # ko‘rsatgan joyidan kesib ro‘yxat qilib qaytaradi

print("*".join(['Tushda', 'korgan', 'umlar']))  # ro‘yxatdagi elementlarni belgi bilan qo‘shadi
print(book.replace(" ", "*"))  # almashtiradi birinchisini o‘rniga ikkinchisini qo‘yadi

a = input ("eng yaxshi oyinchi Naminatsiyasi: ")
if a == "Ulugbekov Muhammadiy" :
   print("Juda To'g'ri")
else:
   print("jinni bolibsanu")
 