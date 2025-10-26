import random
from hubiNumbarka import hubi_numbarka


HARAAGA=200
# numbarkaas='252612611666'

def warbixin_kooban():
    print('1. Last Action\n2. Wareejintii U danbesay \n3. Iibsashadi U danbeysay')
    choice =input()
    if choice == '1':
        print(random.choice(lastAction))
    elif choice == '2':
        print('1. U dirtay \n2. Ka Heshay')
        wareejin=input('')
        if wareejin == '1' or wareejin == '2':
            if wareejin == '1':
                action = 'U Wareejisay'
                haraagacusub = HARAAGA - transaction
            else:
                action = 'Ka Hesha'
                haraagacusub = HARAAGA + transaction


            print('Fadlan Gali Namabarka')
            numberka = input('')
            isphoneValid = hubi_numbarka(numberka)
            if isphoneValid:
                print(f'${transaction} Ayaad {action} {numberka} Haraagaagu Waa ${haraagacusub}')

        else :
            print('Welcome!')
    elif choice == '3':
        print('Fadlan Gali Aqoonsiga Ganacsiga')
        aqoonsi = input('')
        if aqoonsi in marchents:
            print(f'[EVC-Plus] Tix : {GenerateTixraac()} Waxaad ${transaction} U Dirtay {marchents[aqoonsi]} ({aqoonsi}) Haraagaagu Waa ${HARAAGA - transaction}')
        else:
            print('No Transaction')

def GenerateTixraac():
    tixraac = ''
    for _ in range(11):
        tixraac += str(random.randrange(0,10))
    return tixraac

def GenerateRandomNumber():
    number='61'
    for _ in range(7):
        number += str(random.randrange(0,10))
    return number

transaction=random.randrange(1,201)
lastAction=[
    f'${transaction} Ayaad U Wareejisay {GenerateRandomNumber()} Haraagaagu Waa ${HARAAGA-transaction}',
    f'${transaction} Ayaad Ka heshay {GenerateRandomNumber()} Haraagaagu Waa ${HARAAGA+transaction}'

    ]

marchents = {
    '111111': 'Wadani Auto Car Spare Parts',
    '222222': 'Xamar Fitness Center',
    '333333': 'Xalwo Baariyow',
    '444444': 'Aasiya Beauty Salon',
    '555555': 'Hayat Market Cashier Thirteen'
}