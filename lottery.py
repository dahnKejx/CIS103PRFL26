import random
from datetime import datetime

stime = datetime.now()
print(f'programm started -> {stime}')

def pwrb():
    tpwrb = []
    
    while len(tpwrb) < 5:
        num = random.randint(1, 69)
        if num not in tpwrb:
            tpwrb.append(num)              
        tpwrb.sort()
    
    print(f'powerball -> {tpwrb}')
    return tpwrb

def megam():
    tpwrb = []
    
    while len(tpwrb) < 5:
        num = random.randint(1, 70)
        if num not in tpwrb:
            tpwrb.append(num)       
        tpwrb.sort()
    
    print(f'mega million -> {tpwrb}')
    return tpwrb

def ldl():
    tpwrb = []
    
    while len(tpwrb) < 5:
        num = random.randint(1, 45)
        if num not in tpwrb:
            tpwrb.append(num)       
        tpwrb.sort()
    
    print(f'lucky day lotto -> {tpwrb}')
    return tpwrb

def lotto():
    tpwrb = []
    
    while len(tpwrb) < 6:
        num = random.randint(1, 52)
        if num not in tpwrb:
            tpwrb.append(num)
        tpwrb.sort()     
        
    
    print(f'lotto -> {tpwrb}')
    return tpwrb
    
def main():
    q = 0
    while q == 0:
        print('1. powerball')
        print('2. mega million')
        print('3. lucky day lotto')
        print('4. lotto')
        print('')
        print('')
        print('9. quit')
        
        menu = int(input('-> '))
            
        if menu == 1:
            pwrb()
            
            q = int(input('again? 0 - yes, 1 - quit:'))
        elif menu == 2:
            megam()
            
            q = int(input('again? 0 - yes, 1 - quit:'))
        elif menu == 3:
            ldl()
            
            q = int(input('again? 0 - yes, 1 - quit:'))
        elif menu == 4:
            lotto()
            
            q = int(input('again? 0 - yes, 1 - quit:'))
        elif menu == 9:
            endt = datetime.now()
            print(f'programm finished at -> {endt}')
            
            break
        else:
            print('invalid input')
            q = int(input('again? 0 - yes, 1 - quit:'))
main()

