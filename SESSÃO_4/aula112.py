# AULA 112(175)
'''
count é um iterador sem fim(itertools)
'''

from itertools import count

c1 = count(start=10, step=2)
r1 = range(10, 20, 2)

for i in c1:
    if i >= 20:
        break
    print(i)

print()

for i in r1:
    print(i)