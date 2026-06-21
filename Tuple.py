Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
L=[1,'ata',325,'*']
type(L)
<class 'list'>
>>> T=(1,'ata',325,'*')<class 'list'>
SyntaxError: invalid syntax
>>> T=(1,'ata',325,'*')
>>> T
(1, 'ata', 325, '*')
>>> L
[1, 'ata', 325, '*']
>>> type(T)
<class 'tuple'>
>>> L[0]
1
>>> L[0]=23
>>> L
[23, 'ata', 325, '*']
>>> T(0)=23
SyntaxError: cannot assign to function call here. Maybe you meant '==' instead of '='?
>>> #Tuple veri tipi liste gibi değiştirilemez sabittir.Bir kere tanımlanır daha da değiştirilemez
>>> #tuple  hafızada daha az yer kaplıyor listeye göre.Eğer değiştirmen gerekmiyorsa tuple kullanıyoruz.
