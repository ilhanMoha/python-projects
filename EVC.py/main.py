
from kaarkahadalka import kaarka_ku_hadalka
from bixibiil import bixi_biilka
from UWareeji import U_Wareeji_EVCPlus
from warbixinkooban import warbixin_kooban
from maareynta import maareynta_EVC
from salambank import Salaam_Bank

user_pin = '5449'

HARAAGA=200

numbarkaas='252612611666'
options="""1. Itus Haraaga
2. Kaarka Hadalka
3. Bixi Bill
4. U Wareeji EVCPlus
5. Warbixin Kooban
6. Salaam Bank
7. Maareynta
8. Bill Payment"""

code = input('')

if code == '*770#':
    print('Fadlan Soo Gali Pin_kaaga')
    pin = input('').strip()

    if user_pin == pin:
        print(options)
        choice=input('')

        if choice =='1':
            print(f'Haraagagu Waa {HARAAGA}$')

        elif choice =='2':
            kaarka_ku_hadalka()
        elif choice == '3':
            bixi_biilka()
        elif choice == '4':
            U_Wareeji_EVCPlus()
        elif choice == '5':
            warbixin_kooban()
        elif choice == '7':
            maareynta_EVC()
        elif choice == '6':
            Salaam_Bank()

    else:
        print('Nambarka Sirta ah Waa Qalad')

elif code.startswith("*712*"):
    print('Fadlan Gali Pin-kaada')

else:
    print("Qaabka aad u isticmashe waa qalad")