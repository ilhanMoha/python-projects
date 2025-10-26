from hubiNumbarka import hubi_numbarka

numbarkaas='252612611666'
HARAAGA=200

def kaarka_ku_hadalka():
    print('1.ku shubo Airtime \n2. Ugu shub Airtime')
    choice=input('')

    if choice == '1':
        kushub(numbarkaas)

    elif choice == '2':
        print('Fadlan Gali Nambarka')
        numberka=input('')
        isphoneValid= hubi_numbarka(numberka)

        if isphoneValid:
            kushub(numberka)

def kushub(number):
    print('Fadlan Soo Gali Lacagta')
    lacagta=input('')
    print(f'Ma hubtaa inaad {lacagta}$ ugu shubtid {number}')
    print('1. Haa \n2. Maya')
    hubinta=input('')

    if hubinta =='1':
        if int(lacagta) > HARAAGA:
            print(f'Haraaga Xisaabtaada Kuugu Mafilna,mobile No: {numbarkaas}')

        else:
            print(f'[EVCPlus] waxaad {lacagta}$ ugu shubtay {number}, Haraagaagu waa {HARAAGA-int(lacagta)}$')

    else:
        print('Mahadsanid!')