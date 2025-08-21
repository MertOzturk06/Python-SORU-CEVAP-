import time
import random


def questions_list():
    questions=[
        {"q":"(5*2)-3 ?","a":"7"},
        {"q":"Türkiye'nin en büyük 3.ŞEHRİ nedir?","a":"izmir"},
        {"q":"Çankırı hangi bölgede yer alır?","a":"iç anadolu"},
        {"q":"Türkiye Cumhuriyeti'nin kurucusu M.Kemal Atatürk hangi hastalıktan dolayı vefat etmiştir?","a":"siroz"},
        {"q":"Hatay ne zaman T.C. topraklarına katılmıştır?","a":"1939"},
        {"q":"Berlin Duvarı Hangi Yıl Yıkılmıştır?","a":"1989"},
        {"q":"Japonya'nın WW2 teslimiyetinde hangi ülke işgalden kurtulmuştur ?","a":"kore"},
        {"q": "Dünyada en uzun nehir hangisidir?", "a": "nil"},
        {"q": "I. Dünya Savaşı hangi yıllar arasında olmuştur?", "a": "1914-1918"},
        {"q": "Einstein hangi teorisi ile ünlüdür?", "a": "görelilik"},
        {"q": "Türkiye’nin yüzölçümü en büyük ili hangisidir?", "a": "konya"},
        {"q": "İnsan vücudunda kaç tane kemik bulunur?", "a": "206"},
        {"q": "Dünya'nın en kalabalık ikinci ülkesi hangisidir?", "a": "hindistan"},
    ]

    return random.sample(questions,5)



def have_fun():
    print("-----------------------------")
    print("BİLGİ: Sana rastgele 5 tane soru soracağız ve sen de bu soruları doğru cevaplamaya çalışacaksın. ")
    print("-----------------------------")

    take_whole_questions=questions_list()

    total_puan=0

    your_answer_array=[]


    for i , question in enumerate(take_whole_questions,1):
        answer=input(f"{i}.soru : {question['q']}  ").strip().lower()


        if answer == question['a'] :
            print("Doğru Cevap...")
            total_puan = total_puan + 20
            print(f"Şu anki puanınız : {total_puan}")
            your_answer_array.append(answer)

        if answer != question['a'] or answer == "":
            print(f"Maalesef Yanlış Cevapladınız . Doğru cevap {question['a']}")    
            total_puan = total_puan - 15
            print(f"Şu anki puanınız : {total_puan}")
            your_answer_array.append(answer)


    print("--------------------------------------")
    print("Sorularımız bitmiştir")  
    print("--------------------------------------")
    time.sleep(1.1)
      
    print(f"Toplam Skorunuz = {total_puan}")
    print("--------------------------------------")
    time.sleep(1)
    print("Verdiğiniz Cevaplar:")

    for i ,ans in  enumerate(your_answer_array,1):
        print(f"{i}.soru : {ans}")

    print("Lütfen BİRKAÇ SANİYE bekleyiniz...")
    time.sleep(2.2)   
    again_ask() 

    



def again_ask():
    print("Oyunumu oynadığınız iin çok teşekkür ederim 😇")
    print("Oyuna tekrar başlamak istiyorsanız lütfen '1' e , eğer oyunu sonlandırmak istiyorsanız lütfen '2' ye basınız")

    while True:
        ask_again=input("Lütfen Geçerli Bir Değer Giriniz:   ")

        if ask_again == "":
            print("Geçerli bir değer girmeniz gerekiyor...")

        elif ask_again == "1":
            print("Oyuna ozaman tekrardan başlayalım 🤩")  
            time.sleep(2)
            have_fun()
            break

        elif ask_again == "2":
            print("Oyundan Çıkılıyor....")
            time.sleep(1.5)
            print("Oyundan Çıktınız")
            break





def welcome():
    print("Python ile hazırladığım Soru-Cevap oyununa hoşgeldiniz....")
    time.sleep(1.11)

    while True:
        print("Oyuna başlamak için lütfen '1' tuşuna basınız . Eğer oyundan çıkmak istiyorsanız '2' tuşuna basınız....")
        take_begin=input("Lütfen Başlatma Seçeneği Giriniz:  ")

        if take_begin.strip() == "1":
            print("🤩 Ozaman Oyuna Başalayalım ✨")
            time.sleep(1.05)
            have_fun()
            break

        if take_begin.strip() == "2":
            print("Oyundan Çıkılıyor....")
            time.sleep(2)
            print("Oyundan Çıktınız")
            break

        if take_begin.strip() == "":
            print("Lütfen geçerli bir değer giriniz...")



welcome()
