Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
# X,Y,Z ismindeki 3 farklı değişkene 'BTK' ataması yapınız
X=Y=ZZ"BTK"
SyntaxError: invalid syntax
X=Y=Z="BTK"
#Bir değişkenin tipini öğrenmek için hangi komut kullanılır?
type(X)
<class 'str'>
i=0
j=0
i=i+j
i+=j
>>> #Az önckeki tanımı daha kısa yaz
>>> #Az önckeki tanımı daha kısa yaz(yukarıda)
>>> #B ve C ismindeki iki değişkenin içeriklerini birbirine atayan tek satırlık kodu yazın
>>> B,C=C,B
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    B,C=C,B
NameError: name 'C' is not defined
>>> B=0
>>> C=4
>>> B,C=C,B
>>> print(B)
4
>>> t=20+15-10
>>> x=t/4+7
>>> print(x)
13.25
>>> #Python dilinde komut olarak kullanılan keywords değişken ismi olarak kullanılamazlar. Python dilindeki anahtar kelimeleri yazdıran kodlar :
>>> import keyword
>>> keyword.kwlist
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
>>> 
>>> b=40
>>> C=str(B)+'5'
>>> print(C)
45
>>> 45
45
>>> B=40
>>> C=str(B)+'5'
>>> print(C)
405
>>> type(C)
<class 'str'>
