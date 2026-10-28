from datetime import datetime

stime = datetime.now()
print(f'programm started at -> {stime}')

def recursive_sum(num):
    if num == 1:
        return num 
    else:
        return num + recursive_sum(num - 1)

def main():
    ans = 0
    while ans == 0:
        fnum = input('enter a number -> ')
        
        if fnum.strip() == '':
            print('invalid input -> cannot be blank')
            continue
            
        try:
            num = int(fnum)
            if num < 0:
                print('invalid input -> cannot be negative')
                continue
            
            total_sum = recursive_sum(num)
            
            for x in range(num, 0, -1):
                if x > 1:
                    print(x, end=" + ")
                else:
                    print(x, end=" = ")
            print(total_sum)
            print(f'{num} yields a sum of {total_sum}')
        
        except ValueError:
            print('invalid input -> must be a number')
            continue
        
        ans = int(input('0 - continue, 1 - stop -> '))
        
main()