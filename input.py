Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> isim=input("İsminiz:")
İsminiz:Irem
>>> print("isim:",isim)
isim: Irem
>>> type(isim)
<class 'str'>
>>> yas=int(input("yasınız.:"))
yasınız.:15
>>> print("yas",yas)
yas 15
>>> type(yas)
<class 'int'>
>>> sinif=float(input("Kaça gidiyorsun.:"))
Kaça gidiyorsun.:3
>>> type(sinif)
<class 'float'>
>>> hata=input("Ad')
...            
SyntaxError: unterminated string literal (detected at line 1)
>>> hatayok=input("Ad")
...            
Ad:Irem
>>> type(hatayok)
...            
<class 'str'>
