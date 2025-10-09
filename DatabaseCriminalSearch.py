
wantedlist = ['joe','frank ','chloe ','criminal','criminal jr']
search=input('Input a name to search on the criminal database').lower()
for i in wantedlist:
    if i == search:
        print('Theres a Match ' +i ,' is in the database')
    else:
        print('Searching')

print('No matches found or database searched completely')
    

    
