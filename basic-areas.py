import math
print('# Areas')

while True:
    print('Choose one: \n1.Square \n2.Triangle \n3.Circle \n4.Rectangle \n5.Kite \n6.Trapezoid \n7.Parallelogram')
    choice = input('(Num) >> ')

    try:
        response = int(choice)
    except ValueError:
        print('Please input number.')
        continue

    match response:
        case 1:
            # Square
            side = int(input('Number for sides: '))
            print('Result: ', side * side)
        case 2:
            # Triangle
            triangleType = int(input('\nChoose type: \n1.Scalene \n2.Equilateral \n3.Isosceles \n4.Right Angled \n>> '))
            match triangleType:
                case 1:
                    # Scalene
                    includeHeight = input('Include Height? y for yes: ')

                    if includeHeight == 'y' or includeHeight == 'Y':
                        base = int(input('Number for base: '))
                        height = int(input('Number for height: '))

                        result = base * height * 0.5
                        print(result)
                    else:
                        # Heron Formula
                        side1 = int(input('Number for side 1: '))
                        side2 = int(input('Number for side 2: '))
                        side3 = int(input('Nummber for side 3: '))

                        s = (side1 + side2 + side3) / 2

                        result = math.sqrt(s * (s - side1) * (s - side2) * (s - side3))
                        print('Result', result)
                case 2:
                    # Equilateral
                    sides = int(input('Number for sides: '))

                    result = (sides * sides * math.sqrt(3)) / 4
                    print(result)
                case 3:
                    # Isosceles
                    searchHeight = input('Search for hight instead? y for yes: ')

                    if searchHeight == 'y' or searchHeight == 'Y':
                        sides = int(input('Number for sides: '))
                        base = int(input('Number for base: '))

                        height = math.sqrt((sides ** 2) - ((base / 2) ** 2) )
                        print(height)
                    else:
                        base = int(input('Number for base: '))
                        height = int(input('Number for height: '))

                        result = 0.5 * base * height
                        print(result)
                case 4:
                    # Right Angled
                    base = int(input('Number for base: '))
                    height = int(input('Number for height: '))

                    result = 0.5 * base * height
                    print(result)
                case _:
                    print('Invalid type. Choose 1 - 4.')
                    continue
        case 3:
            # Circle
            pi = math.pi
            useDiameter = input('\nUse diameter? y for yes: ')
            if useDiameter == 'y' or useDiameter == 'Y':
                diameter = int(input('Number for diameter: '))

                result = 0.25 * pi * (diameter * diameter)
                print(result)
            else:
                radius = int(input('Number for radius: '))

                result = pi * (radius * radius)
                print(result)
        case 4:
            # Rectangle
            base = int(input('Number for base: '))
            height = int(input('Number for height: '))

            result = base * height
            print(result)
        case 5:
            # Kite
            diagonal1 = int(input('Number for diagonal 1: '))
            diagonal2 = int(input('Number for diagonal 2: '))

            result = 0.5 * diagonal1 * diagonal2
            print(result)
        case 6:
            # Trapezoid
            trapezoidType = int(input('\nChoose type: \n1.Scalene \n2.Isosceles \n3.Right Angled \n>> '))
            match trapezoidType:
                case 1:
                    # Scalene
                    includeHeight = input('Use Height? y for yes: ')
                    if includeHeight == 'y' or includeHeight == 'Y':
                        topBase = int(input('Number for top base: '))
                        botBase = int(input('Number for bottom base: '))
                        height = int(input('Number for height: '))

                        result = 0.5 * (topBase + botBase) * height
                        print(result)
                    else:
                        # Heron-like Formula - Use when the height is unknown
                        side1 = int(input('Number for side 1: '))
                        side2 = int(input('Number for side 2: '))
                        side3 = int(input('Number for side 3: '))
                        side4 = int(input('Number for side 4: '))

                        s = (side1 + side2 + side3 + side4) / 2
                        result = math.sqrt((s - side1) * (s - side2) * (s - side1 - side3) * (s - side1 - side4))
                case 2:
                    # Isosceles
                    includeHeight = input('Use Height? y for yes: ')
                    if includeHeight == 'y' or includeHeight == 'Y':
                        topBase = int(input('Number for top base: '))
                        botBase = int(input('Number for bottom base: '))
                        height = int(input('Number for height: '))

                        result = 0.5 * (topBase + botBase) * height
                        print(result)
                    else:
                        topBase = int(input('Number for top base: '))
                        botBase = int(input('Number for bottom base: '))
                        parallelSide = int(input('Number for parallel side: '))

                        result = 0.5 * (topBase + botBase) * math.sqrt((parallelSide ** 2) - (((botBase - topBase) / 2) ** 2))
                        print(result)
                case 3:
                    # Right Angled
                    topBase = int(input('Number for top base: '))
                    botBase = int(input('Number for bottom base: '))
                    height = int(input('Number for height: '))

                    result = 0.5 * (topBase + botBase) * height
                    print(result)
                case _:
                    print('Invalid type. Choose 1 - 3.')
                    continue
        case 7:
            # Parallelogram
            includeHeight = input('Use Height? y for yes: ')
            if includeHeight == 'y' or includeHeight == 'Y':
                base = int(input('Number for base: '))
                height = int(input('Number for height: '))

                result = base * height
                print(result)
            else:
                base = int(input('Number for base: '))
                side = int(input('Number for side: '))
                corner = int(input('Corner degree: '))

                result = base * side * math.sin(math.radians(corner))
                print(result)
        case _:
            print('Invalid option.')
            continue
    again = input('Again? y for yes: ')
    if again == 'y' or again == 'Y':
        continue
    else:
        break
