deskno=0
list=['ali','can','miray','zeynep']
name=input('What is your name?')
if name=='ali':
    deskno=5
if name=='can':
    deskno=6
if name=='miray':
    deskno=7
if name=='zeynep':
    deskno=8
if name in list:
    print('You can come in.',deskno,'is your desk number')
else:  #bunun yerine if name not in list de diyebilirsin!
    print('You cannot cam in because your name is not available.')
    
