import math

while True:
    a = int(input("Number for a (x^2): ")) 
    b = int(input("Number for b (x): ")) 
    c = int(input("Number for c: "))

    print(f"preview: {a}x^2 {b:+}x {c:+} = 0")
    if a == 0:
        print("a cannot be 0")
        continue

    d = (b ** 2) - (4 * a * c)
    print(f"discriminant: {d}")
    # splits
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a) #x1 means positive
        x2 = (-b - math.sqrt(d)) / (2 * a) #x2 means negative
        print (f"x1 : {x1} \nx2 : {x2}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x : {x}")
    else:
        real = -b / (2 * a)
        imaginary = math.sqrt(abs(d)) / abs(2 * a)
        print(f"x1: {real} + {imaginary}i")
        print(f"x2: {real} - {imaginary}i")

    again = input("again? y/n: ")
    if again.lower() == 'y':
        continue
    else:
        break
