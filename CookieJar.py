
user_input = 999999999999999999999
user_input2 = 999999999999999999999
cookie_jar = 10
while user_input != 'stop':
    while user_input2 not in('eat','bake'):
        user_input2 = input('Do you want to bake or eat cookies? ').lower()
    if user_input == 'eat':
        cookie_jar = int(cookie_jar) - int(1)
    elif user_input == 'bake':
        cookie_jar = int(cookie_jar) + int(1)
    print('There are ' + str(cookie_jar) ,' cookies left')
    user_input = input('Press Enter to Continue or type stop to stop').lower()
