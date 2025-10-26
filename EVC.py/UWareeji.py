from hubiNumbarka  import hubi_numbarka

numbarkaas='252612611666'
HARAAGA=200
def U_Wareeji_EVCPlus():

    print('Fadaln Gali Mobile-ka')
    numberka = input("")
    isphoneValid = hubi_numbarka(numberka)

    if isphoneValid :
        while True:
            try:
                print('Fadlan Gali Lacagta')
                lacagta = int(input(""))
                break
            except:
                print('Fadlan Dooro Lambar Sax Ah')

        if numberka.startswith('0'):

            numberka = numberka[1:]
        print(f'Ma Hubta inaad ${lacagta} u wareejisid 252{numberka}?')
        print('1. Haa \n2. Maya')
        hubid=input('')

        if hubid =='1':

            if lacagta >HARAAGA:
                print(f'Haraaga Xisaabtaada Kuugu Mafilna,Mobile No: {numbarkaas}')

            else:
                print(f'[-EVC-Plus-] ${lacagta} ayaa uwarejise 0{numberka}, Haraagaagu Waa {HARAAGA -  lacagta}$')

        else:
            print('jaaw!')