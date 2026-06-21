Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> Adress='Ankara-Sincan'
>>> Adress2='Yenimahalle'+Adress[10:]
>>> print(Adress2)
Yenimahallecan
>>> Adress=Adress.replace("Ankara","Sincan")
>>> print(Adress)
Sincan-Sincan
>>> Adress=Adress.replace("Ankara","Yenimahalle")
... print(Adress)
... 
SyntaxError: multiple statements found while compiling a single statement
>>> Adress=Adress.replace("Ankara","Yenimahalle")
... print(Adress)
SyntaxError: multiple statements found while compiling a single statement
>>> Adress=Adress.replace("Ankara","Yenimahalle"):
... print(Adress)
SyntaxError: invalid syntax
