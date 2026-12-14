print('# Factorial')
num = int(input('Input a number to factor: '))
result = 1

for i in range(1, num + 1):
    result = result * i

print('Result: ', result)
