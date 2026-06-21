word=input("Lütfen kelimeyi giriniz:")
print(word,'nin tersi',word[::-1],'dir')
if word==word[::-1]:
    print(word,'bir polindrom')
else:
    print(word,'polindrom değildir')
