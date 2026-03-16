
name = "Murad"
name1 = "Ali' nin"
age = 19
price = 29.99
is_swimming = True

print(29.99)
print("Asaqida yazdiqimiz deyiskenler")


print("Menim" + "adim" + "Soyadim")
print(f"Yashi{age}")
print(name + " simvollarla ")
print("adiniz " +name1)
print("yasniz " + str(age))
print("QIYMET " + str(price))
print("uze bilir " + str(is_swimming))

# printe format istifade ederek.
print(f"simvolarla{name}")
print(f"Admin ad ;A {name1}")
print(f"Yashi{age}")
print(f"qiymet {price}")
print(f"uze bilir {is_swimming}")

my_name = ""
__my_name = ""
myName = " Murad "

name = "Murad"
name1 = "Ali' nin"
age = 19
price = 29.99
is_swimming = True

print(f"{name1} simvolarla olan {price}")
print("ad -> {} qiymet {} ".format( price,name1))

operatorlar

apple_price = 25
orange_price = 10

result = apple_price + orange_price
print(result)
print(f"almanin qiymeti; {apple_price} , mandarin qiymeti {orange_price}, toplam qiymet {result}")
print("almanin qiymeti" , apple_price)
print(f"almanin {apple_price} qiymeti; , mandarin qiymeti {orange_price}, toplam qiymet {result}")

grape = 14.99
banan = 4.99
result = grape - banan
print(result)

number_one = 25
number_two = 4.99
number_three = 5

result = number_one * number_two
print(result)
print(number_one * number_two)
number_three = 1_000_000
print(number_three)

number1 = 15.9
number2 = 10.2

result = number1 / number2
print(round(result, 3))

number = 30
number1 = 6

result = number / number1
print(result)


number1 = -15
print(abs(number1))
number2 = 10
print(number2 * number2)

number1 = 4
netice = number1  ** 5
print(netice)

number1 = 15.99
netice = int(number1)

print(netice)

tam_eded = 30
netice2 = float(tam_eded)
print(netice2)

number = 15
number2 = 14
print(number > number2)
print(number < number2)
print(number == number2)
print(number != number2)
print(number >= number2)
print(number <= number2)

number = 15

if number >= 10:
    print('number is greater than 10')
else:
    print("sizin yasiniz asagidir")
