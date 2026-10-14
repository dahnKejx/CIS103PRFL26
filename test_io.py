def main():
        filename = 'c:/temp/testfile5.txt'
        rcdcnt = 0
        datafile = open(filename, 'r')
        line = datafile.readline()
        print('here are the sales amount -> ')
        while line != '':
            print('line before split -> ' + line)    
            (a,b,c) = line.split(',')
            print('a is -> ' + a)
            print('b is -> ' + b)
            print('c is -> ' + c)
            line = datafile.readline()
            rcdcnt = rcdcnt + 1
        datafile.close()
        print('number of records read -> ' + str(rcdcnt))
        print('---done')
main()