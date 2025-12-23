# talaba = {
#     "ism": "Firdavs",
#     "yosh": 13,
#     "kurs": "Python"
# }

# print(talaba.keys())       # dict_keys(['ism', 'yosh', 'kurs'])
# print(talaba.values())     # dict_values(['Firdavs', 13, 'Python'])
# print(talaba.get("yosh"))  # 13

# #1
# # dict.clear() → Lug‘atdagi barcha elementlarni o‘chiradi.
# d = {"ism": "Ali", "yosh": 99}
# d.clear()
# print(d)  # {}

# #2
# # dict.copy() → Lug‘atning nusxasini qaytaradi.
# a = {"ism": "Ali"}
# b = a.copy()
# print(b)  # {'ism': 'Ali'}

# #3
# # dict.fromkeys(seq, value) → Yangi lug‘at yaratadi, seq dagi har bir element kalit bo‘ladi,
# #  qiymat esa value.
# x = dict.fromkeys(["a", "b", "c"], 0)
# print(x)  # {'a': 0, 'b': 0, 'c': 0}

# #4
# # dict.get(key, default) → Kalit qiymatini qaytaradi, agar mavjud bo‘lmasa default.
# d = {"ism": "Ali"}
# print(d.get("ism"))     # Ali
# print(d.get("yosh", 0)) # 0

# #5
# # dict.items() → Lug‘atdagi barcha (kalit, qiymat) juftliklarini qaytaradi.
# d = {"ism": "Ali", "yosh": 13}
# print(d.items())  # dict_items([('ism', 'Ali'), ('yosh', 13)])

# #6
# # dict.keys() → Faqat barcha kalitlarni qaytaradi.
# print(d.keys())  # dict_keys(['ism', 'yosh'])

# #7
# # dict.values() → Faqat barcha qiymatlarni qaytaradi.
# print(d.values())  # dict_values(['Ali', 13])

# #8
# # dict.pop(key, default) → Kalitni o‘chiradi va qiymatini qaytaradi, topilmasa default.
# d = {"ism": "Ali", "yosh": 13}
# print(d.pop("yosh"))  # 13
# print(d)  # {'ism': 'Ali'}

# #9
# # dict.popitem() → Oxirgi qo‘shilgan elementni o‘chiradi va qaytaradi.
# d = {"ism": "Ali", "yosh": 13}
# print(d.popitem())  # ('yosh', 13)

# #10
# # dict.setdefault(key, default) → Agar kalit bo‘lmasa, yangi element qo‘shadi.
# d = {"ism": "Ali"}
# d.setdefault("yosh", 13)
# print(d)  # {'ism': 'Ali', 'yosh': 13}

# #11
# # dict.update(other_dict) → Boshqa lug‘at elementlarini qo‘shadi yoki yangilaydi.
# d = {"ism": "Ali"}
# d.update({"yosh": 13})
# print(d)  # {'ism': 'Ali', 'yosh': 13}



# # Lug'at yaratamiz
# talaba = {
#     "ism": "Firdavs",
#     "yosh": 13,
#     "kurs": "Python"
# }

# print("Kalitlar:", talaba.keys())        # keys()
# print("Qiymatlar:", talaba.values())     # values()
# print("Elementlar:", talaba.items())     # items()

# print("Ism:", talaba.get("ism"))         # get()
# print("Manzil:", talaba.get("manzil", "Topilmadi"))

# talaba.update({"yosh": 14})              # update()
# print("Yangilangan lug'at:", talaba)

# talaba.pop("kurs")                       # pop()
# print("O'chirilganidan keyin:", talaba)

# talaba.setdefault("manzil", "Andijon shahar")  # setdefault()
# print("Yangi kalit qo'shildi:", talaba)

# talaba.clear()                           # clear()
# print("Bo'sh lug'at:", talaba)
# 📌 Natija (bosqichma-bosqich chiqadi):

# Kalitlar: dict_keys(['ism', 'yosh', 'kurs'])
# Qiymatlar: dict_values(['Firdavs', 13, 'Python'])
# Elementlar: dict_items([('ism', 'Firdavs'), ('yosh', 13), ('kurs', 'Python')])
# Ism: Firdavs
# Manzil: Topilmadi
# Yangilangan lug'at: {'ism': 'Firdavs', 'yosh': 14, 'kurs': 'Python'}
# O'chirilganidan keyin: {'ism': 'Firdavs', 'yosh': 14}
# Yangi kalit qo'shildi: {'ism': 'Firdavs', 'yosh': 14, 'manzil': 'Toshkent'}
# Bo'sh lug'at: {}


text = "Python is a programming language." 
" It is very popular and easy to learn." 
" Many people use Python to make websites, games, and apps. Python is also good " 
"for working with data and artificial intelligence. Students like Python because the code is simple " 
"and clear."


while True :
    text += 1
    print(text.split())










