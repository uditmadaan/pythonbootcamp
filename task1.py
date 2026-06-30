Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> lst = [1,2,3,3,3,4,4,5]
... count = {}
... for i in lst:
...     occ = 0           
...     for j in lst:
...         if i == j:
...             occ += 1
...     count[i] = occ
... print(count)
... 
... most = lst[0]
... max_count = count[most]
... for num in lst:
...     if count[num] > max_count:
...         max_count = count[num]
...         most = num
... 
