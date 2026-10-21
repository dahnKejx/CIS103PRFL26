from datetime import datetime 
stime = datetime.now() 
print(f'program started at -> {stime}') 
months = [ "January", 
          "February", 
          "March", 
          "April", 
          "May", 
          "June", 
          "July", 
          "August", 
          "September", 
          "October", 
          "November", 
          "December" ] 
rainfall = [] 
month_index = 0 
 
ans = 'y'
while ans =='y': 
    if month_index == len(months): 
        
        break 
    entry = input(f'enter rainfall for {months[month_index]}: ').strip() 
    
    if entry == '':
        print('rainfall cannot be blank.')  
     
    try: 
        amount = float(entry) 
        if amount < 0: 
            print('rainfall cannot be negative.') 
             
    except ValueError: 
        print('enter a valid number.') 
         
    rainfall.append(amount) 
    month_index = month_index + 1 
     
    highest = max(rainfall) 
    lowest = min(rainfall) 
    total = sum(rainfall) 
    average = total / len(rainfall) 
    print(f'data list -> {rainfall}') 
    print(f'highest -> {months[rainfall.index(highest)]} {highest}') 
    print(f'lowest -> {months[rainfall.index(lowest)]} {lowest}') 
    print(f'total -> {total}') 
    print(f'average -> {average}') 
