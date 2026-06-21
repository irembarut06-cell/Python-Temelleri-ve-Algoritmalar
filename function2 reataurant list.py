def greeting(name):   #name burada parametre:bir fonksiyonu çalıştırıken kullanılmasını istediğimiz değerler parametredir.
    print("dear",name,"welcome to our restourant")
while True:
    Name=input("What is your name?")
    if (Name=="stop"):
       break
    greeting(Name)
