def sayi_uret():
    import random
    return random.randint(1, 100)

def tahmin_al(mesaj):
    while True:
        try:
            sayi = int(input(mesaj))
            return sayi
        except ValueError:
            print("Invalid input! Please enter a number.")

def ipucu_ver(tahmin, sayi):
    if tahmin > sayi:
        print("Too high!")
    elif tahmin < sayi:
        print("Too low!")
def rekoru_oku():
    try:
        with open("rekor.txt", "r") as f:
            return int(f.read())
    except:
        return None

def rekoru_yaz(deneme):
    with open("rekor.txt", "w") as f:
        f.write(str(deneme))

def oyun_oyna():
    ...
def oyun_oyna():
    sayi = sayi_uret()
    tahmin = tahmin_al("Guess a number between 1-100: ")
    deneme = 1
    tahminler = []  # boş liste oluşturduk
    
    while tahmin != sayi:
        tahminler.append(tahmin)  # her tahmini listeye ekle
        ipucu_ver(tahmin, sayi)
        tahmin = tahmin_al("Try again: ")
        deneme += 1
    
    tahminler.append(tahmin)  # son doğru tahmini de ekle
    rekor = rekoru_oku()
    if rekor is None or deneme < rekor:
        rekoru_yaz(deneme)
        print(f"New record: {deneme} attempts!")
    else:
        print(f"Current record: {rekor} attempts.")
    sonuc_goster(deneme, tahminler)  # listeyi de gönder

def sonuc_goster(deneme, tahminler):
    print(f"You got it in {deneme} attempts!")
    print(f"Your guesses: {tahminler}")
    print("Thanks for playing. Goodbye!")
    print(f"Sorted: {sorted(tahminler)}")


def rekoru_yaz(deneme):
    with open("rekor.txt", "w") as f:
        f.write(str(deneme))
oyun_oyna()