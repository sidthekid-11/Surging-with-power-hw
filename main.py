num = int(input("Enter your number: "))

while num > 1:

    if num % 8 != 0:
        print("Not a power of 8")
        break

    num = num // 8

if num == 1:
    print("Power of 8")#i used not operator instead of the recent way we used in power of 2 & 4