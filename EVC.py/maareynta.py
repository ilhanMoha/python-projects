

numbarkaas='252612611666'

def maareynta_EVC():
    print('1. Bdal Lambarka Sirta Ah\n2. Badal Luuqad\n3. Wargilin Mobile Lumay\n4. Lacag Xirasho')
    choice = input('')
    if choice == '1':

        print('Fadlan Gali Pin-kaaga Cusub')
        pin_cusub = input('')
        print('Hubi Pin-kaaga Cusub')
        hubi_pin = input('')
        if pin_cusub == hubi_pin:
            print('[EVC-Plus] Waad Ku guuleysatay In aad Badasho PIN-kaaga')
        else:
            print('BYE')


    elif choice == '2':
        print('1. English\n2. Arabi')
        luqad = input('')
        if luqad == '1':
            print('[EVC-Plus] You have successfully Changed your languege')
        elif luqad == '2':
            print('[EVC-Plus] لقد تم تغيير لغتك بنجاح')
        else:
            print('Nabaadiino!')

    elif choice == '3':
        print('Fadlan Gali Mobileka Lumay')
        Mobile_Lumay = input('')
        isphoveViled = hubi_numbarka(Mobile_Lumay)
        if isphoveViled:
            print('Fadlan Gali Lanbarkiisa Sirta Ah')
            sirta = input('')
            if sirta :
                print(f'Ma Hubtaa In Aad U Diiwaan Geliso Lumid Number-kaan {Mobile_Lumay}?')
                print('1. Haa \n2. Maya')
                hubid = input('')
                if hubid == '1':
                    print(f'[EVC-Plus] Waxaad lumid udiiwan galisay mobileka {Mobile_Lumay}')
                else:
                    print('see you')

    elif choice == '4':
            print('Fadlan Gali Lanbarkii aad ku qaladay.')
            Lanbar_Qalad = input('')
            isphoveViled = hubi_numbarka(Lanbar_Qalad)
            if isphoveViled:
                print('Fadlan Gali Lanbarkii Loorabay.')
                nambar_saxan = input('')
                isphoveTwoViled = hubi_numbarka(nambar_saxan)
                if isphoveTwoViled:
                    difference = check_Match_Of_Number(Lanbar_Qalad , nambar_saxan)
                    if difference <= 2:
                        print('Fadlan Gali Macluumaad. ')
                        lacagta = input('')
                        print('Ma Hubtaa in aad xirato lacagtaan.')
                        print('1. Haa \n2. Maya')
                        hubid = input('')
                        if hubid == '1':
                            print('[EVC-Plus] Lacag Diridaadii Waa Laxanibay, Waxaan Kuuugu Adeegi  Doonaa Sida Ugu Dhaqsiyaha Badan Macaamiil.')
                        else:
                            print('NABAD GALYOOOOOOOOOOOO!')
                    else:
                        print('Fadlan Jooji Tuugnimada.')

def check_Match_Of_Number(num1 ,num2):
    if len(num1) == '10':
        num1 = num1[1:]
    if len(num2) == '10':
        num2 = num2[1:]
    differences = 0
    for i in range(len(num2)):
        if num1[i] != num2[i]:
            differences += 1
    return differences

def hubi_numbarka(numbar):
    if len(numbar) not in [9,10]:
        print('Nambarkaan Maha Mid Jira')
        return False

    if numbar == numbarkaas[3:] or numbar == f'0{numbarkaas[3:]}':
        print('Labada Nambar Iskumid Manoqon Karaan! ')
        return False

    if not numbar.startswith('61') and not numbar.startswith('061'):
        print('Fadlan Iska Sax!')
        return False

    if not numbar.isdigit():
        print('Lambarka Waa Qalad!')
        return False
    return True

