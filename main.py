from converter import celsius_to_fahrenheit

print('Temperature Converter')

try:
    celcius = float(input('Enter a temperature in celsius: '))
    fahrenheit = celsius_to_fahrenheit(celcius)
    print(f'{celcius} degrees C is equal to {fahrenheit} degrees f')

except ValueError:
    print('invalid input, please enter a number: ')