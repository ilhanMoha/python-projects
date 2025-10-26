from hubiNumbarka import hubi_numbarka
HARAAGA=200
numbarkaas='252612611666'
def bixi_biilka():
    print('1. Post Paid\n2.Ku iibso')
    choice= input('')
    if choice == '1':
        print('1. Ogoow Biilka\n2. Bixi Biil\n3.Ka Bixi')
        option=input('')
        if option =='1':
            print('error occured, please try again later')
        elif option =='2'    :
            print('Fadlan Gali Lacagta')
            lacagta=input('')
            print(f'Ma Hubta inaad Bixisid Biil Lacagtiisutahay: ${lacagta} ')
            print('1. Haa\n2. Maya')
            hubid=input('')
            if hubid == '1':
                if int(lacagta) >HARAAGA:
                    print(f'Haraaga Xisaabtaada Kuugu Mafilna,mobile No: {numbarkaas}')
                else :
                    print('error occured, please try again later')
            else:
                print('Macsalaamo!')
        elif option =='3':
            print('Fadlan Gali Mobile-ka')
            numberka = input('')
            isphonevalid= hubi_numbarka(numberka)
            if isphonevalid:
                print('Fadlan Gali Lacagta')
                lacagta= input('')
                print(f'Ma Hubta inaad Bixisid Biil Lacagtiisutahay: ${lacagta} oo laga rabo Tel No:  {numberka}')
                print('1. Haa\n2. Maya')
                hubid=input('')
                if hubid == '1':
                    if int(lacagta) >HARAAGA:
                        print(f'Haraaga Xisaabtaada Kuugu Mafilna,mobile No: {numbarkaas}')
                    else :
                        print('error occured, please try again later')
                else:
                    print('Thanks!')