#1-masala
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]
tartiblangan_sozlar = sorted(words, key=len, reverse=True)

birinchi = tartiblangan_sozlar[0]
ikkinchi = tartiblangan_sozlar[1]

print("1-chi eng uzun soz:", birinchi)
print("2-chi eng uzun soz:", ikkinchi)

#2-maasala
text = input("matn kiriting: ")

for i in range(len(text)):
    print(f"{i+1} - {text[i]}")

#3-masala
name = input("Ismni kiriting: ")

if len(name) <= 2:
    print(name)
else:
    first = name[0]
    last = name[-1]
    middle = "X" * (len(name) - 2)
    print(first + middle + last)
