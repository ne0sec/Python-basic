
import random
def son_top(x):
    """ 1 dan x gacha bo'lgan sonni topish o'yini"""

    random_son = random.randint(1, x)
    taxminlar_soni = 0
    while True:
        taxmin= int(input(f"1 dan {x} gacha bo'lgan sonni taxmin qiling: "))
        taxminlar_soni += 1
        if taxmin < random_son:
            print("Siz topa olmadingiz,siz kichkina sonni taxmin qildingiz. Yana urinib ko'ring.")
        elif taxmin > random_son:
            print("Siz topa olmadingiz,siz katta sonni taxmin qildingiz. Yana urinib ko'ring.")
        else:
            print(f"Tabriklayman! Siz {taxminlar_soni} ta taxmin bilan sonni topdingiz.")
            break   
    return taxminlar_soni

def son_top_computer(x):
    """ Kompyuter 1 dan x gacha bo'lgan sonni topadi"""

    input(f"1 dan {x} gacha bo'lgan son o'ylang va 'Enter' tugmasini bosing, men topishga harakat qilaman.")
    quyi_chegara = 1
    yuqori_chegara = x
    taxminlar_soni = 0
    while True:
        taxmin = (random.randint(quyi_chegara, yuqori_chegara))
        taxminlar_soni += 1     
        if taxmin <yuqori_chegara:
            print(f"Menning taxminim: {taxmin}. Agar bu son siz o'ylagan sondan kichik bo'lsa, 'k' ni kiriting. Agar katta bo'lsa, 'b' ni kiriting. Agar to'g'ri bo'lsa, 't' ni kiriting.")
            javob = input(">> ")
            if javob == 'k':
                quyi_chegara = taxmin + 1
            elif javob == 'b':
                yuqori_chegara = taxmin - 1
            elif javob == 't':
                print(f"Men {taxminlar_soni} ta taxmin bilan sonni topdim!")
                break
            else:
                print("Noto'g'ri javob. Iltimos, 'k', 'b', yoki 't' ni kiriting.")
        else:
            print(f"Menning taxminim: {taxmin}. Agar bu son siz o'ylagan sondan kichik bo'lsa, 'k' ni kiriting. Agar katta bo'lsa, 'b' ni kiriting. Agar to'g'ri bo'lsa, 't' ni kiriting.")
            javob = input(">> ")
            if javob == 'k':
                quyi_chegara = taxmin + 1
            elif javob == 'b':
                yuqori_chegara = taxmin - 1
            elif javob == 't':
                print(f"Men {taxminlar_soni} ta taxmin bilan sonni topdim!")
                break
            else:
                print("Noto'g'ri javob. Iltimos, 'k', 'b', yoki 't' ni kiriting.")
    return taxminlar_soni   

def play():

    print("Salom. Sonni top o'yiniga xush kelibsiz! Siz va men sonni topish o'yinini o'ynaymiz.")
    while True:
        boshlash=input("Quyidagilardan birini tanlang va kiriting:Agar 1 sonini kiritsangiz  Men son o'ylayman, siz topasiz. Agar 2 sonini kiritsangiz Siz son o'ylaysiz, men topaman: >> ")

        if boshlash=="1":
            print("Men son o'ylayman, siz topasiz.")
            sonlar=int(input("1 dan nechchigacha son o'ylashimni xohlaysiz son kiriting? >> "))
            
            taxminlar_soni_user = son_top(sonlar)
            taxminlar_soni_computer = son_top_computer(sonlar)

        elif boshlash=="2":
            print("Siz son o'ylaysiz, men topaman.")
            sonlar=int(input("1 dan nechchigacha son o'ylashimni xohlaysiz son kiriting? >> "))
            taxminlar_soni_computer = son_top_computer(sonlar)
            taxminlar_soni_user = son_top(sonlar)
        else:
            print("Noto'g'ri tanlov. Iltimos, 1 yoki 2 ni kiriting.")
            continue    
        
        if taxminlar_soni_user < taxminlar_soni_computer:
            print("Tabriklayman! Siz g'olib bo'ldingiz!")
        elif taxminlar_soni_user > taxminlar_soni_computer:
            print("Afsuski, men g'olib bo'ldim! Yana o'ynashni xohlaysizmi?")
        else:
            print("Durrang! Yana o'ynashni xohlaysizmi?")
        yana_oyin=input("Agar yana o'ynashni xohlasangiz 'ha' ni kiriting, agar o'ynamoqchi bo'lmasangiz 'yo'q' ni kiriting: >> ")
        if yana_oyin.lower() != 'ha':
            print("O'yin uchun rahmat! Yana ko'rishguncha!")
            break   


play()