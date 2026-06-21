Python 3.14.5 (main, May 21 2026, 23:23:37) [GCC 16.1.1 20260430] on linux
Enter "help" below or click "Help" above for more information.
>>> K={1,'hg','*',325}
>>> K
{'hg', 1, 325, '*'}
>>> K=set('alkıs')
>>> K
{'l', 'a', 'ı', 's', 'k'}
>>> type(K)
<class 'set'>
>>> k1={1,2,3,4,5}
>>> k2={1,3,6,8,9}
>>> k1|k2
{1, 2, 3, 4, 5, 6, 8, 9}
>>> k2|k1
{1, 2, 3, 4, 5, 6, 8, 9}
>>> k1&k2
{1, 3}
>>> k1-k2
{2, 4, 5}
>>> k2-k1
{8, 9, 6}
