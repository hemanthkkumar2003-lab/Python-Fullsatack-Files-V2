'''n=int(input())
for i in range(1,11):
    print(n,'*',i,'=',n*i)
    print(f'{n}*{i}={n*i}')'''


'''n=int(input())
upto=int(input())
for i in range(1,upto+1):
    print(f'{n}*{i}={n*i}')'''


'''n=int(input())
upto=int(input())
for i in range(1,upto+1):
    print(f'{n}*{i}={n*i}')
    if i%10==0:
        print()'''

#TO GET A-Z(65-91) and a-z(97-123)

'''for i in range(65,91):
    print(chr(i),end=' ')
print()

for i in range(97,123):
    print(chr(i),end=' ')'''

'''start=65
while start<91:
    print(chr(start),end=' ')
    start+=1'''
    
'''print()
start=90
while start>=65:
    print(chr(start),end=' ')
    start-=1'''
'''
n='DeVeloPErS'
c=[]
for i in n:
    if i.isupper():
        print(i,end=' ')
print()
for i in n:
    if i.islower():
        print(i,end=' ')'''

'''n='DeVeloPErS'
for i in n:
    if i.isupper():
        print(i.lower(),end=' ')
    else:
        print(i.upper(),end=' ')
        


n='DeVeloPErs'
i=0
while i<len(n):
    if n[i].isupper():
        print(n[i].lower(),end=' ')
    else:
        print(n[i].upper(),end=' ')
    i+=1
'''
'''
c='coder'
i=len(c)-1
while i>=0:
    print(c[i],end=' ')
    i-=1
'''

w='madam'
temp=w
rev=[]
i=len(temp)-1
while i>-1:
    rev.append(temp[i])
    i-=1
final=''.join(rev)
if final==w:
    print('palindrome')
else:
    print('not a palindrome')
