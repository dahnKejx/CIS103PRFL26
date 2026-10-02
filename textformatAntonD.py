def main():
    thetext = '''
      Python was conceived in the late 1980's by Netherlands programmer
Guido Van Rossum and rolled out in 1991. Developing the language
was a hobby project for Van Rossum to keep him occupied over
Christmas, though he soon began implementing the language at
his employer Centrum Wiskunde & Informatica (CWI). The name of
the language was inspired by Monty Python's Flying Circus, and
today users of this code often work in references to Monty Python.
Python is one of the most popular programming languages in the
world. As a scripting language that can automate a complex series
of tasks, Python is used on the back end of many web applications,
games, and digital and animated special effects. Sites like YouTube
and Instagram are among some of the titans that rely on this
language to support both front-end and back-end functionality.  
    '''

    textlen = len(thetext)
    print(f'the length of the text is -> {textlen}')
    
    cleantext = thetext.strip()
    print(thetext)
    print(f'the length of the stripped text -> {len(cleantext)}')

    thecount = cleantext.count('the')
    print(f'amount of "the" in the text -> {thecount}')

    if cleantext.count('little'):
        littlecount = cleantext.find('little')
        if littlecount > 0:
            print(f'amount of "little" in the text -> {littlecount}')
        else:
            print('no "little" were found in the text.')
    else:
        print('no "little" were found.')
 
    if cleantext.count('titan'):
        ttncnt = cleantext.find('titan')
        if ttncnt > 0:
            print(f'amount of "titan" in the text -> {ttncnt}')
        else:
            print('no "titan" were found in the text.')
    else:
        print('no "titan" were found in the text.')

    cleantext.find('appl')
    appl = 'appl'
    print(f'position of "appl" -> {cleantext.find(appl)}')

    thetext2 = thetext

    thetext2.replace("Python", "PYTHON")
    print(thetext2)
    
    return
main()



