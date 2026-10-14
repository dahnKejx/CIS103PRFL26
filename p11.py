def fread():
    filenameout = 'c:/temp/p11/points.txt'
    rcdcnt = 0
    datafile = open(filenameout, 'r')
    while datafile != '':
        line = datafile.readline()
        rcdcnt = rcdcnt + 1
        datafile.close()
    print('number of records read -> ' + str(rcdcnt))

def()
    
def fwrite():
    filenamein = 'c:/temp/p11/grades.txt'

        
def main():
    print('---programm started')       
    fread()
