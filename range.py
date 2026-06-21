Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> range(0,5)
range(0, 5)
>>> range(4)
range(0, 4)
>>> range(1,10,2)
range(1, 10, 2)
>>> #1den 10a kadar 2şer 2şer
>>> range(15,3,-4) #15,11,7,3
range(15, 3, -4)
>>> for s
SyntaxError: invalid syntax
>>> for a in range(0,5):
...     print(a)
... 
...     
0
1
2
3
4
>>> for a in range(1,10,2):
...     print(a)
... 
...     
1
3
5
7
9
>>> for a in range(15,3,-4):
...     print(a)
... 
...     
15
11
7
>>> for a in range[1,2,3,4,5]:
...     print(a)

    
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    for a in range[1,2,3,4,5]:
TypeError: type 'range' is not subscriptable
for a in range[1,2,3,4]
SyntaxError: expected ':'
for a in range[1,2,3,4]:
    print(a)

    
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    for a in range[1,2,3,4]:
TypeError: type 'range' is not subscriptable
list(range(0,5))
[0, 1, 2, 3, 4]
