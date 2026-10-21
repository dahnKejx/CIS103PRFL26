from datetime import datetime
stime = datetime.now()
print(f'programm started at -> {stime}')

def main():
    romdt = {1: 'I',
             2: 'II',
             3: 'III',
             4: 'IV',
             5: 'V',
             6: 'VI',
             7: 'VII',
             8: 'VIII',
             9: 'IX',
             10: 'X',
             11: 'XI',
             12: 'XII',
             13: 'XIII',
             14: 'XIV',
             15: 'XV',
             16: 'XVI',
             17: 'XVII',
             18: 'XVIII',
             19: 'XIX',
             20: 'XX',
             21: 'XXI',
             22: 'XXII',
             23: 'XXIII',
             24: 'XXIV'}
    
    ans = 'y' 
    while ans.lower() == 'y':
        input_num = input('enter a number from 1 to 24 -> ')
        if len(input_num.strip()) <= 0: 
            print('invalid input -> cannot be empty.')
                
        try: 
            x = int(input_num) 
        except ValueError: 
            print('invalid input -> must be a number.') 
        else:
            if x <= 0: 
                ans = 'n' 
                break
            
            if x in romdt:
                key = x
                print(f'roman of {x} -> {romdt[key]}')
            
            if x not in romdt:
                add = input('would you like to add a number to dictionary? y/n -> ')
                if add == 'y':
                    value_add = input(f'enter roman of {x} -> ')
                    if len(value_add) <= 0:
                        print('invalid input -> cannot be empty.')
                    elif value_add.isalpha():
                        romdt[x] = value_add
                    else:
                        print('invalid input -> must be alphabetic.')
                        
                    dtlen = len(romdt)
                    print(f'lenght of dictionary -> {dtlen}.')
                    print(romdt)
                else:
                    break
                            
            if ans == 'y': 
                ans = input('again? y/n -> ')
        
        
main()
etime = datetime.now()
print(f'programm finished at -> {etime}.')
        