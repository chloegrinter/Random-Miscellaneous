injury_severity = input('Enter injury severity').lower()
if injury_severity == 'severe':
    print('Players injury is severe. Immediate medical attention needed')
elif injury_severity == 'moderate':
    print('Players injury is moderate. Consulation with medical staff required')
elif injury_severity == 'mild':
    print('Player injury is mild, Rest and basic care advised')
else:
    print('Invalid injury severity input, please enter mild, moderate or severe')

match injury_severity:
    case 'severe':
        print('Players injury is severe. Immediate medical attention needed')
    case 'moderate':
        print('Players injury is moderate. Consulation with medical staff required')
    case 'mild':
        print('Player injury is mild, Rest and basic care advised')
    case _:
        print('Invalid injury severity input, please enter mild, moderate or severe')
