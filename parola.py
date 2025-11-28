import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

uzunluk = int(input("Parolanın uzunluğunu girin: "))
parola = ""
for _ in range(uzunluk):
    parola += random.choice(karakterler)
print("Oluşturulan parola:", parola)
