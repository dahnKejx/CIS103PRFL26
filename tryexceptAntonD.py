def acres(): 
    try: 
        a = float(input('enter acres -> ')) 
        if a < 0:
            print('cannot be negative.') 
        else: 
            h = a * 0.4047 
            print(a, ' converts to ', h, ' hectares')
    except ValueError:
        print('input error - acres') 
        
def quarts(): 
    try: 
        qt = float(input('enter quarts -> ')) 
        if qt < 0: 
            print('cannot be negative.') 
        else: 
            lt = qt * 0.946353 
            print(qt, ' converts to ', lt, ' liters') 
    except ValueError: 
        print('input error - quarts.') 

def fahr(): 
    try:
        f = float(input('enter fahrenheit -> ')) 
        k = (f - 32) * (5 / 9) + 273.15 
        print(f, ' converts to ', k, ' kelvin') 
    except ValueError: 
        print('input error - fahrenheit') 

while 1 == 1: 
    print('--- program started ---')
    acres()
    print('---------------')
    quarts()
    print('---------------')
    fahr()
    print('---------------')
    again = input('again y/n? ') 
    print('==========') 
    if again != 'y': 
        print('--done')
        break

    #1996lexusls400!~
