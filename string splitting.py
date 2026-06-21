Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
S='PYTHON'

S[:]
'PYTHON'
>>> S[3:]
'HON'
>>> S[:2]
'PY'
>>> S[1:5]
'YTHO'
>>> S[1::2]#1den başlayıp ikişerikişer atlayarak harfleri yazıyor
'YHN'
>>> S[1:6:3]#1den başlayarak 6. elemana kadar 3er 3er
'YO'
>>> S[::-1]
'NOHTYP'
>>> 
>>> 
>>> 
>>> 
>>> S='PYTHON'
>>> S2=S[:3]+'T'+S[4:]
>>> print(S2)
PYTTON
