

xona_turlari=["oddiy","orta",'komfort']
xonalar={
    1:{
        "xona_turi":xona_turlari[0],
        "narxi": 50,
        "holat":'bosh',
        "kimga_tegishli":""
    },
    2:{
        "xona_turi":xona_turlari[0],
        "narxi": 50,
        "holat":'bosh',
        "kimga_tegishli":""
    },
    3:{
        "xona_turi":xona_turlari[1],
        "narxi": 100,
        "holat":'bosh',
        "kimga_tegishli":""
    },
    4:{
        "xona_turi":xona_turlari[2],
        "narxi": 150,
        "holat":'bosh',
        "kimga_tegishli":""
    },
    5:{
        "xona_turi":xona_turlari[2],
        "narxi": 150,
        "holat":'bosh',
        "kimga_tegishli":""
    }
}

def xonalarni_korsatish():
    for raqam,value in xonalar.items():
        if not  value["kimga_tegishli"]:
            value["kimga_tegishli"]="Hozircha bo'sh"
        print(f"""          
    {raqam}-xona: 
            xona-turi: {value['xona_turi']}
            narxi:  {value['narxi']}
            holat:  {value['holat']}
            kimga_tegishli: {value['kimga_tegishli']} \n""")
        


def band_qilish():
    print("Quyidagi bo'sh xonalardan qaysi birini tanlaysiz:")
    for raqam,value in xonalar.items():
        if value["holat"] == 'bosh':
            print(f"""          
    {raqam}-xona: 
            xona-turi: {value['xona_turi']}
            narxi:  {value['narxi']}
            holat:  {value['holat']}
            kimga_tegishli: {value['kimga_tegishli']}  \n""")


    a=True
    while a:
        xona_tanlash=int(input('xona tanlang: '))
        
        if xonalar[xona_tanlash]["holat"] == 'bosh':
                ism_familya = input("Iltimos,Ism va familyangizni ayting xonani sizni nomizga band qilamiz: ")
                xonalar[xona_tanlash]['kimga_tegishli']=ism_familya
                xonalar[xona_tanlash]['holat']='band'
                print(f"Hurmatli {ism_familya}  {xona_tanlash} xona sizni nomizga olindi.")
                break
        else:
            print("Bo'sh xona tanlang!!! ")
            



def boshatish():
    xona_raqami= int(input("Bo'shatmoqchi bo'lgan xonangiz raqami: "))
    kun=int(input("Siz nechchi kun qoldingiz: "))
    ism_familya=input("Ism familyangizni kiriting: ")
    umumiy_hisob=kun*1000*xonalar[xona_raqami]["narxi"]
    if xonalar[xona_raqami]['holat'] == 'band':
        if xonalar[xona_raqami]['kimga_tegishli'] == ism_familya:

            xonalar[xona_raqami]['holat']="bosh"
            xonalar[xona_raqami]['kimga_tegishli']=""
            print(f"Sizdan umumiy  {umumiy_hisob} so'm bo'ldi")
        else:
            print("xona sizga tegishli emas")

    else:
        print("Bu xona bo'sh siz unda turmagansiz! ")



def menyu():
    print("assalomu alaykum bizni mehminhonamizga xush kelibsiz.")
    while True:
        xizmat=input("""Iltimos,Quyidagi xizmatlardan birini tanlang: ::\n
        1. Xonalar holatini ko'rish
        2.Xonani band qilish (Check-in)
        3.Xonani bo'shatish va hisob-kitob qilish (Check-out)
        4.Dasturdan chiqish \n va son kiriting: >> """)

        if xizmat== '1':
            xonalarni_korsatish()
        elif xizmat == '2':
            band_qilish()
        elif xizmat == '3':
            boshatish()
        elif xizmat == '4':
            print("Dasturdan chiqdingiz ")
            break
        else:
            print("iltimos to'g'ri son kiriting ")
menyu()