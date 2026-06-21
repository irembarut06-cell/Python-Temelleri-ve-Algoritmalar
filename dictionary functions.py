Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
S={'bir':1,'iki':2,'üç':3,'dört':4}
S.get('bir',"yok")
SyntaxError: multiple statements found while compiling a single statement
S={'bir':1,'iki':2,'üç':3,'dört':4}
S.get('bir',"yok")
SyntaxError: multiple statements found while compiling a single statement
KeyboardInterrupt
S={'bir':1,'iki':2,'üç':3,'dört':4}
S.get('bir',"yok")
1
S.get('üç',"yok")
3
S.get('yedi',"yok")
'yok'
S.pop('üç')
3
>>> S
{'bir': 1, 'iki': 2, 'dört': 4}
>>> S.keys()
dict_keys(['bir', 'iki', 'dört'])
>>> S.vlues
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    S.vlues
AttributeError: 'dict' object has no attribute 'vlues'. Did you mean: 'values'?
>>> S.values
<built-in method values of dict object at 0x7f2f69ba4580>
>>> S.values()
dict_values([1, 2, 4])
>>> dict_values([1, 2, 4])
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    dict_values([1, 2, 4])
NameError: name 'dict_values' is not defined
>>> S.items()
dict_items([('bir', 1), ('iki', 2), ('dört', 4)])
