from datetime import datetime
def grades_cnt():
    a_grade = 0
    b_grade = 0
    c_grade = 0
    d_grade = 0
    f_grade = 0
    if grade == 'A':
        a_grade = a_grade + 1
    elif grade == 'B':
        b_grade = b_grade + 1
    elif grade == 'C':
        c_grade = c_grade + 1
    elif grade == 'D':
        d_grade = d_grade + 1
    else:
        f_grade = f_grade + 1
    
    print(f'number of A`s - > {a_grade}')
    print(f'number of B`s - > {b_grade}')
    print(f'number of C`s - > {c_grade}')
    print(f'number of D`s - > {f_grade}')
    print(f'number of F`s - > {f_grade}')
        
def main():
    time = datetime.now()
    print('=' * 30)
    print(f'programm started at -> {time}')

    #counts
    cnt_read = 0
    cnt_good = 0
    cnt_error = 0
    
    a_grade = 0
    b_grade = 0
    c_grade = 0
    d_grade = 0
    f_grade = 0

    input_file = open('C:/temp/p11/points.txt', 'r')
    grade_file = open('C:/temp/p11/grades.txt', 'w')
    error_file = open('C:/temp/p11/error.txt', 'w')

    line = input_file.readline()

    while line != '':
        line_c = line.strip()
        
        if line_c != '':
            cnt_read = cnt_read + 1
            id_number, name, points_str = line_c.split(',')
            fields = id_number, name, points_str
            #checks the length of the fields
            if len(fields) < 3:
                error_msg = 'invalid record format -> missing columns'
                error_file.write(f'{line_c}, {error_msg}\n')
                cnt_error = cnt_error + 1
            else:
                valid = 'true'
                error_msg = ''
                points = 0
                
                try:
                    points = int(points_str)
                    
                    if points < 0 or points > 1000:
                        error_msg = 'points must be between 0 and 1000'
                        valid = 'false'
                        
                except ValueError:
                    error_msg = 'point must be numeric'
                    valid = 'false'
                    
                

                if valid == 'true':
                    if points >= 900:
                        grade = 'A'
                        a_grade = a_grade + 1
                    elif points >= 800 and points <= 899:
                        grade = 'B'
                        b_grade = b_grade + 1
                    elif points >= 700 and points <= 799:
                        grade = 'C'
                        c_grade = c_grade + 1
                    elif points >= 600 and points <= 699:
                        grade = 'D'
                        d_grade = d_grade + 1
                    else:
                        grade = 'F'
                        f_grade = f_grade + 1
                    
                    

                    grade_file.write(f'{id_number}, {name}, {points}, {grade}\n')
                    cnt_good = cnt_good + 1
                else:
                    error_file.write(f'{id_number}, {name}, {points_str}, {error_msg}\n')
                    cnt_error = cnt_error + 1

        line = input_file.readline()
        
    input_file.close()
    grade_file.close()
    error_file.close()
    
    print('\n' + '=' * 30)
    print('proccess results!')
    print('=' * 30)
    print(f'number of records read -> {cnt_read}')
    print(f'number of A`s - > {a_grade}')
    print(f'number of B`s - > {b_grade}')
    print(f'number of C`s - > {c_grade}')
    print(f'number of D`s - > {f_grade}')
    print(f'number of F`s - > {f_grade}')
    print(f'number of good grades -> {cnt_good}')
    print(f'number of error records -> {cnt_error}')
    endtime = datetime.now()
    print(f'programm ended at -> {endtime}')
    print('-' * 30)
    
main()
