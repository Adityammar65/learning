import math
print('# Phytagoras')

while True:
    print('What do you want to calculate? \n 1. a \n 2. b \n 3. c')
    choice = input('(Num) >> ')
    
    try:
        response = int(choice)
    except ValueError:
        print('Not a number. \n')
        continue

    match response:
        case 1:
            b = int(input('Number for b: ')) 
            c = int(input('Number for c: '))

            a = math.sqrt(( c ** 2 ) - ( b ** 2 ))
            print(a)
        case 2:
            a = int(input('Number for a: '))
            c = int(input('Number for c: '))

            b = math.sqrt(( c ** 2) - ( a ** 2 ))
            print(b)
        case 3:
            a = int(input('Number for a: '))
            b = int(input('Number for b: '))

            c = math.sqrt(( a ** 2 ) + ( b ** 2 ))
            print(c)
        case _:
            print('Invalid Option. \n Pick 1 to 3. \n')
            continue

    again = input('Again? (y to continue) >> ')
    if again == 'y' or again == 'Y':
        continue
    else:
        break
