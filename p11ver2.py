def main():
    print('--------------------programm started')

    #counts
    cnt_read = 0
    cnt_good = 0
    cnt_error = 0

    input_file = open('points.txt', 'r')
    grade_file = open('grades.txt', 'w')
    error_file = open('error.txt', 'w')

    line = input_file.readline()

    while line != '':
        cnt_read = cnt_read + 1
        line_c = line.strip()
        if not line_c:
            line = input_file.readline()
        #IMPORTANT
        fields = line_c.split(',')

        if len(fields) < 3:
            error_msg = 'invalid record format -> missing columns'
            error_file.write(f'{line_c}, {error_msg}\n')
            cnt_error = cnt_error + 1
            line = input_file.readline()
            valid = 'true'

        if not input_file.isdigit():
            error_msg = 'point must be numeric'
            valid = 'false'
        else:
            points = int(input_file)
            if points < 0 or points > 1000:
                error_msg = 'points must be between 0 and 1000'

        if valid = 'true':
            if points >= 900:
                grade = 'A'
            elif points >= 800 and points <= 899:
                grade = 'B'
            elif points >= 700 and points <= 799:
                grade = 'C'
            elif points >= 600 and points <= 699:
                grade = 'D'
            else:
                grade = 'F'

            grade_file.write(f'{id_number}, {name}, {points}, {grade}\n')
            cnt_good = cnt_good + 1
        else:
            error_file.write(f'{id_number}, {name}, {points_str}, {error_msg}\n')
            cnt_error = cnt_good + 1

        line = input_file.readline()

    input_file.close()
    grade_file.close()
    error_file.close()
    
    print('\n' + '=' * 30)
    print('proccess results!')
    print('=' * 30)
    print(f'number of records read -> {cnt_read}')
    print(f'number of good grades -> {cnt_good}')
    print(f'number of error records -> {cnt_error}')
    print('-' * 30)
    
main()