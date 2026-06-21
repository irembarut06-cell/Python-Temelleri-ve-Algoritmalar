Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> Cep=0
>>> Cep=Cep+10
>>> print(Cep)
10
>>> Ce+=10
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    Ce+=10
NameError: name 'Ce' is not defined. Did you mean: 'Cep'?
>>> print(Cep)
10
>>> Cep+=10
>>> print(Cep)
20
>>> Cep/=2
>>> print(Cep)
10.0
>>> Cep-=4
>>> print(Cep)
6.0
>>> Cep//=4
>>> print(Cep)
1.0
>>> Cep%=2
>>> print(Cep)
1.0
>>> 
...  
>>> # i=i+j+8 => i+=j+8
>>> 
