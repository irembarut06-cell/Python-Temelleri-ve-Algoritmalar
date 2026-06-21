Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> print("/\n/\/\n\/\\\n\")
...       
SyntaxError: unterminated string literal (detected at line 1); perhaps you escaped the end quote?
>>> print(/\n/\/\n\/\\\n\)
...       
SyntaxError: invalid syntax
>>> print("/\n/\/\n\/\\\n\ ")
...       
/
/\/
\/\
\ 
>>> print(" /\n/\/\n\/\\\n \ ")
...       
 /
/\/
\/\
 \ 
