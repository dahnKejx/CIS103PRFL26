# property tax program calculator 2
def getinput(msg):
    xin = float(input(msg))
    return xin

def main():
    print('\n'* 10)
    AssesmentLevel = 0.1
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45
    PropertyValue = getinput('Enter value of property: ')
    LocalTaxRate = getinput('Enter local tax rate: ')
    StateEqualizer = getinput('Enter state equalizer rate: ')
    print('\n'* 10)
    AssessedValue= PropertyValue * AssesmentLevel
    EqualizeValue = AssessedValue * StateEqualizer
    PropertyTaxBefore = EqualizeValue * (LocalTaxRate/100)
    TotalPropertyTax = PropertyTaxBefore - HomeOwnerEx - SeniorCEX
    print('\n'* 10)
    print(' Property tax due: ', TotalPropertyTax)
    print('\n'* 10)
    return
main()
