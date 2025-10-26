# def greeting():
#     print("hellow wold")
# greeting()

# def name():
#     print("ilhaan")
# name()



# def math():
#     x= int(input("x: "))
#     y= int(input("y: "))
#     total=x+y
#     print(total)
# math()

# def userinfo(name,age):
#     print(f'my name is {name}')
#     print(f'my age is {age}')
# userinfo('ilhan' ,20)

# def logIn(username,password):
#     if username == 'ilhan' and password == 123:
#         print('welcom')
#     else:
#         print('wrong credentials')
# logIn('ali',444)
# logIn('faaduma',122)
# logIn('ilhan',123)

# def number(v):
#     if v %2==0:
#         print('even')
#     else:
#         print('odd')
# number(10)
# number(11)

# def taskes(x):
#     return x*x
# print(taskes(2))
# print(taskes(8))

# def number(base , exponent):
#     return base ** exponent
# num = number(3,3)
# print(num)

# name = input("What is your name? ")
# print("Hello, " + name + "!")

#11/24/2024

# def number (end):
#     for i in range(1,end+1):
#         print(i)
# number(10)

# def evennumber(n):
#     for i in range(n):
#         if i % 2==0:
#          print(i)
# evennumber(20)

# def  multiplication(n):
#     for i in range(1,12):
#         print(f'n: {n}x{i} = {n*i}')
# multiplication(3)

# def number(n):
#     total=0
#     count=1
#     while count <= n:
#         total+=count
#         count+=1
#     return total
# # x= number(4)
# # print(x)
# print(number(4))

# def greater_number(num1,num2):
#     if num1 > num2:
#         return num1
#     else :
#         return num2
# print(greater_number(0,9))

###local scope(those created inside function) localka fakshanka lagu dhaxsameye lee lagu dhax isticmaali karaa.
###global fakshanka gudihiisa iyo banaankiisa waa loogu wici karaa. TUSAALE
# var1=1
# def number():
#     var2=2
#     print(var2)
#     print(var1)
# print(var1)

# def printNum(n1=1, n2=2): # default Values
#     print(f'n1 is {n1}')
#     print(f'n2 is {n2}')
# printNum(n2=20, n1=10) # passing Naming Arguments
# printNum(20, 10)
# printNum()
