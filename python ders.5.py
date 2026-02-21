# import random
# import time

# kullanıcılar = list()

# def kullanıcı_ekle(x):

#     print("-"*30)
#     print("kullanıcı ekleme ekranına hpşgeldiniz ")
#     ekle = input ("lütfen eklenecek kullnıcıyı yazın :")
#     kullanıcılar.append(ekle)
# input("kullanıcı eklendi devam etmek için enter tuşuna basın...")



# def kullanıcı_gör(x):
#     sayı=1
#     print("-"*30)
#     for i in x:
#         print(str(sayı)+"kullanıcı_adı:",i)
#         sayı += 1
#     print("-"*30)
# input("kullanıcı eklendi devam etmek için enter tuşuna basın...")


# def seç(x):
#     print("-"*30)
#     sayı =1
#     kişi_seç = int (input("kaç kişi seçilsin ? : "))
#     rastgele_seç = random.sample(x, kişi_seç)
    
#     for i in rastgele_seç:
#         print(str(sayı)+"kullanıcı_adı:",i)
#         sayı += 1
#         print("diğer kişi sistemden çekiliyor ...")
#         time.sleep(3)
#     print("-"*30)
# input("kullanıcı eklendi devam etmek için enter tuşuna basın...")


# def salla(x):
#     print("-"*30)
#     sayı = 1
#     random.shuffle(x)
#     for i in x:
#         print(str(sayı)+"kullanıcı_adı:",i)
#         sayı += 1
#     print("-"*30)
# input("kullanıcı eklendi devam etmek için enter tuşuna basın...")


# while True:
#     print("***ÇEKİLİŞ UYGULAMASINA HOŞGELDİNİZ ***")
#     seçim = int(input("1-kullanıcı ekle\n2-kullanıcıları gör\n3-seç\n4-salla\n5-çıkış\nseçiminiz : "))

#     if seçim == 1:
#         kullanıcı_ekle(kullanıcılar)    
#     elif seçim == 2:
#         kullanıcı_gör(kullanıcılar)
#     elif seçim == 3:
#         print("kullanıcı seçme işlemi yapılıyor...")
#         time.sleep(2)
#         seç(kullanıcılar)
#     elif seçim == 4:
#         salla(kullanıcılar)
#     elif seçim == 5:
#         print("programdan çıkılıyor...")
#         time.sleep(1)
#         break
#     else:
#         print("hatalı seçim yaptınız lütfen tekrar deneyin")
                        
import random
import time

kullanıcılar = list()


def kullanıcı_ekle(x):
    print("-"*30)
    print("kullanıcı ekleme ekranına hoşgeldiniz")
    ekle = input("lütfen eklenecek kullanıcıyı yazın :")
    kullanıcılar.append(ekle)
    input("kullanıcı eklendi devam etmek için enter tuşuna basın...")


def kullanıcı_gör(x):
    sayı = 1
    print("-"*30)
    for i in x:
        print(str(sayı) + " kullanıcı_adı:", i)
        sayı += 1
    print("-"*30)
    input("devam etmek için enter tuşuna basın...")


def seç(x):
    print("-"*30)
    sayı = 1
    kişi_seç = int(input("kaç kişi seçilsin ? : "))
    rastgele_seç = random.sample(x, kişi_seç)

    for i in rastgele_seç:
        print(str(sayı) + " kullanıcı_adı:", i)
        sayı += 1
        print("diğer kişi sistemden çekiliyor ...")
        time.sleep(3)

    print("-"*30)
    input("devam etmek için enter tuşuna basın...")


def salla(x):
    print("-"*30)
    sayı = 1
    random.shuffle(x)

    for i in x:
        print(str(sayı) + " kullanıcı_adı:", i)
        sayı += 1

    print("-"*30)
    input("devam etmek için enter tuşuna basın...")


while True:
    print("***ÇEKİLİŞ UYGULAMASINA HOŞGELDİNİZ ***")

    seçim = int(input(
        "1-kullanıcı ekle\n"
        "2-kullanıcıları gör\n"
        "3-seç\n"
        "4-salla\n"
        "5-çıkış\n"
        "seçiminiz : "
    ))

    if seçim == 1:
        kullanıcı_ekle(kullanıcılar)

    elif seçim == 2:
        kullanıcı_gör(kullanıcılar)

    elif seçim == 3:
        print("kullanıcı seçme işlemi yapılıyor...")
        time.sleep(2)
        seç(kullanıcılar)

    elif seçim == 4:
        salla(kullanıcılar)

    elif seçim == 5:
        print("programdan çıkılıyor...")
        time.sleep(1)
        break

    else:
        print("hatalı seçim yaptınız lütfen tekrar deneyin")
