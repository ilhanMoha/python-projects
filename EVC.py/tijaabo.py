# import random

# account = '66554433'
# account_HARAAGA = 2000

# transaction=random.randrange(0,989097865645)
# def GenerateRandomNumber():
#     number='01'
#     for i in range(10):
#         number += str(random.randrange(0,12))
#     print(number)
# print(f'{account} Haraageedu waa: {account_HARAAGA} USD IBAN: {transaction}')

# GenerateRandomNumber()

# lacag_dhigasho = '1'
# if lacag_dhigasho:
#     print('Fadlan Gali Lacagta')
#     lacagta = input('')
#     if lacagta :
#         print('Fadlan Gali Macluud')

# waqti = input('')
                    # if waqti ==
                    # print(f'{lacagta} USD AYAA LAGA SAARAY KOONTADAADA BANGIGA {IBAN} LAGUUNA WAREEJIYAA {name} XARUNTA {xarun} Tix: {code2} Xilliga:{waqti}pm')

print("Fadlan Gali OTP:")
OTP = input('').strip()

if OTP.isdigit():  # Hubi in OTP kaliya uu yahay tiro
    print(f"OTP {OTP} waa la xaqiijiyay. Hawshaadii way fushay.")
else:
    print("Fadlan gali tiro sax ah oo OTP ah (kaliya lambarada ayaa la ogol yahay).")
