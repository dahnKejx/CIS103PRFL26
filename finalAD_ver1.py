import random
def main():
    ans = 1 
    while ans == 1:
        n = random.randint(1, 200)
        guess = int(input("Enter an integer from 1 to 200: "))
        attempts = 10
        while n != "guess" or attempts != 0:
            attempts = attempts - 1
            if guess < n:
                print ("guess is low")
                print(f'attempts -> {attempts}')
                guess = int(input("Enter an integer from 1 to 200: "))
            elif guess > n:
                print ("guess is high")
                print(f'attempts -> {attempts}')
                guess = int(input("Enter an integer from 1 to 200: "))
            else:
                print (f'you guessed it! attempts left: {attempts}')
                break
        if attempts == 0:
            print('you lost')
            ans = int(input('again? 1 - y, 0 - n: '))
        
        ans = int(input('again? 1 - y, 0 - n: '))
        
        
main()
