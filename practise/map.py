#User should mention or give how the elements or values to be treated.
'''n=eval(input())
print(n)
'''


#To take integer inputs from user or while runtime
'''n=list(map(int,input().split()))
print(n)'''

'''n=tuple(input().split())
print(n)'''

'''
n=set(input().split())
print(n)'''

'''n=list(map(int,input().split(',')))
print(n)
'''
#Here user has to give 1,2,3,4,5 like this because we mention ',' in split.



#to store data in dictionary.
'''
n=int(input('enter no.of students: '))
d={}
for i in range(n):
    print(f'enter {i+1} student data -')
    name=input('enter name: ')
    marks=int(input('enter the marks: '))
    d[name]=marks
print(d)
'''

d={'john':123,'rohan':456,'balayya':789}
'''print(d.keys())
print(d.values())
print(d.items())
'''
'''
for key,values in d.items():
    print(key,values)
'''

'''
for i in d:
    print(i)
'''

'''
for i in d:
    if i.endswith('n'):
        print(i)
'''
'''
for i in d:
    if len(i)==4:
        print(i)
'''

for i in d:
    if len(i)>4:
        d.pop(i.item())
print(d)
