import random

def validate_numeric_input(prompt):
    while True:
        user_input = input(prompt)
        if user_input.isdigit():
            return user_input
        print("Fadlan gali number saxan)")

name = 'Ilhan Mohamed Hashi'
pinkaada = '223344'
account = '66554433'
account_HARAAGA = 2000
xarun = 'HQBRANCH'
code2 = '766776'

IBAN = random.randrange(0,989097865645)
transaction=random.randrange(0,765873691651)

def Salaam_Bank():
    print('1. Itusi Haraagaaga\n2. Lacag Dhigasho\n3. Lacag Qaadasho\n4. Ka Wareji EVC-Plus\n5. Ka Wareeji Account-gaaga\n6. Hubi Wareejin account\n7. Maareynta Bankiga\n8. Kala Bax')

    choice = input('')
    if choice == '1':
        print('Fadlan Gali Nambarkaada Sirta Ah ')
        user_pin = validate_numeric_input('')

        if pinkaada == user_pin:
            print(f'{account} Haraageedu waa: {account_HARAAGA} USD IBAN: So {IBAN} {transaction}')
        else:
            print('PIN-ka aad gelisay waa khalad')

    elif choice == '2':
        print('Fadlan Gali Lacagta')
        try:
            lacagta = int(validate_numeric_input(''))
            if lacagta <= 0:
                print("Fadlan gali lacag sax ah oo ka weyn 0")
                return
            print('Fadlan Gali Macluumaad')
            macluumaad = input('')
            print('Fadlan Gali Nambarkaada Sirta Ah')
            user_pin = validate_numeric_input('')

            if pinkaada == user_pin:
                print(f'Ma hubtaa inaad ${lacagta} dhigatid Account-kaaga bangiga?')
                print('1. Haa \n2. Maya')
                hubid = input('').strip()
                if hubid == '1':
                    print(f'<EVC-Plus-> Waxaad ${lacagta} ku shubtay bank account-kaaga:{transaction}, Haraagaagu Waa {account_HARAAGA+lacagta}')
                else:
                    print('Hawsha waa la joojiyay')
            else:
                print('Fadlan gali PIN sax ah')
        except ValueError:
            print('Fadlan gali tiro sax ah')

    elif choice == '3':
        print('Fadlan Gali Lacagta')
        try:
            lacagta = int(validate_numeric_input(''))
            if lacagta <= 0:
                print("Fadlan gali lacag sax ah oo ka weyn 0")
                return
            if lacagta > account_HARAAGA:
                print("Haraagaagu kuguma filna")
                return
            print('Fadlan Gali Macluumaad')
            macluumaad = input('')
            print('Fadlan Gali Nambarkaada Sirta Ah')
            user_pin = validate_numeric_input('')

            if pinkaada == user_pin:
                print(f'Ma hubtaa inaad ${lacagta} ka bixisid Account-kaaga bangiga?')
                print('1. Haa \n2. Maya')
                hubid = input('').strip()
                if hubid == '1':
                    print(f'<EVC-Plus-> Waxaad ka labaxday ${lacagta} Xisaabtaada bangiga No: {transaction}, Haraagaagu Waa ${account_HARAAGA-lacagta}')
                else:
                        print('Hawsha waa la joojiyay')
            else:
                print("PIN-ka aad gelisay is kasax")
        except ValueError:
            print('Lacagta aad gelisay waa ka badan tahay haraagaaga')

    elif choice == '4':
        pass

    elif choice == '5':
        print('Fadlan Gali account-gaada ama Mobile')
        account_number = validate_numeric_input('')
        if hubi_numbarka(account_number):
            try:
                print('Fadlan Gali Lacagta')
                lacagta = int(validate_numeric_input(''))
                if lacagta <= 0:
                    print("Fadlan gali lacag sax ah oo ka weyn 0")
                    return
                if lacagta > account_HARAAGA:
                    print("Haraagaagu kuguma filna")
                    return
                print('Fadlan Gali Macluumaad')
                macluumaad = input('')
                print('Fadlan Gali Nambarkaada Sirta Ah')
                user_pin = validate_numeric_input('')

                if pinkaada == user_pin:
                    print(f'Ma hubtaa inaad USD{lacagta} u wareejiso Bank Account:{name}{IBAN}?')
                    print('1. Haa \n2. Maya')
                    hubid = input('').strip()
                    if hubid == '1':
                        print(f'[-EVCPlus-] Hawshaadii way fushay fadlan xaqiiji adigo adeegsanaaya OTP ee fariinta kuugu soo dhacay. Haraagaagu waa ${account_HARAAGA-lacagta}')
                    else:
                            print('Hawsha waa la joojiyay')
                else:
                        print("PIN-ka aad gelisay waa qalad")

            except ValueError:
                print('Fadlan gali tiro sax ah')

    elif choice == '6':
        print('Fadlan Gali OTP')
        otp = validate_numeric_input('')
        if not otp.isdigit() or len(otp) != 6:
            print("Fadlan gali OTP sax ah (6 digits)")
            return
        try:
            print('Fadlan Gali Lacagta')
            lacagta = int(validate_numeric_input(''))
            if lacagta <= 0:
                print("Fadlan gali lacag sax ah oo ka weyn 0")
                return
            if lacagta > account_HARAAGA:
                print("Haraagaagu kuguma filna")
                return
            print('Ma hubtaa in aad aqbasho lacag diridan?')
            print('1. Haa \n2. Maya')
            hubid = input('').strip()

            if hubid == '1':
                print(f'OTP Tix: {code2} waxaad udirtay {IBAN}, haraagaagu waa {account_HARAAGA - lacagta}')
            else:
                print("Fadlan sisaxan u isticmaal")
        except ValueError:
            print('Fadlan gali tiro sax ah')

    elif choice == '7':
        print('1.Badel PIN-ka Bangigaaga\n2.Bedel Passwordka Ebank')
        option = input('')

        if option == '1':
            print('Fadlan Gali Numberkaaga sirta ee Bangiga')
            user_pin = validate_numeric_input('')
            print('Fadlan Gali PIN-ka cusub ee Bangiga')
            pin_cusub = validate_numeric_input('')
            if user_pin == pinkaada:
                print('Hubi PIN-kaaga cusub')
                hubid = validate_numeric_input('')
                if pin_cusub == hubid:
                    print('PIN-kaaga waala badalay')
                else:
                    print('PIN-ka cusub isku mid ma aha')
            else:
                print('PIN-ka hore waa qalad')

        elif option == '2':
            print('Fadlan Gali Numbarkaaga Sirta ee Bangiga')
            user_pin = validate_numeric_input('')
            if user_pin == pinkaada:
                print('Fadlan gali password-ka cusub')
                new_password = input('')
                print('Password-kaaga waala badalay')
            else:
                print('PIN-ka aad gelisay waa qalad')

        else:
            print("Doorasho qalad ah, fadlan dooro 1 ama 2")

    elif choice == '8':
        print('Fadlan Gali aqoonsiga codsida')
        try:
            codsi = validate_numeric_input('')
            if len(codsi) != 6:
                print('Fadlan gali aqoonsi sax ah (6 digits)')
                return
            print('Fadlan Gali PIN-kaaga')
            pin = validate_numeric_input('')
            if pin == pinkaada:
                print(f'Aqoonsi{codsi}')
                print('1. Ogolow\n2. Diid')
                doorasho = input('').strip()
                if doorasho == '1':
                    print('Codsigaaga waa la ogolaaday')
                elif doorasho == '2':
                    print('Codsigaaga waa la diiday')
                else:
                    print('Doorasho qalad ah')
            else:
                print('PIN-ka aad gelisay waa qalad')
        except ValueError:
            print('Fadlan gali tiro sax ah')


def hubi_numbarka(numbar):
    if len(numbar) not in [7,8]:
        print('Lambarka account-ga waa qalad')
        return False

    if numbar == account or numbar == f'0{account}':
        print('Lama ogola inaad lacag u dirto isla account-gaaga')
        return False

    if not numbar.isdigit():
        print('Lambarka waa qalad!')
        return False
    return True

