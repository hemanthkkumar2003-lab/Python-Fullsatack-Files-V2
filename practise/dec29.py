'''n=input().lower()
V=['a','e','i','o','u']
Vc=0
Cc=0
for i in n:
    if i in V:
        Vc+=1
    else:
        Cc+=1
        
print('vowels count: ',Vc)
print('Consonent count: ',Cc)'''

'''
n=[10,20,30,40,50,60]
summ=0
for i in n:
    if i%2==0:
        summ+=i
print(summ)'''

'''
n=[11,20,30,40,50,60]
for i in range(len(n)):
    if i%2==0 and n[i]%2!=0:
        print(n[i],end=' ')
'''

'''n=[11,20,30,40,50,60]
for i in range(len(n)):
    if i%2!=0 and n[i]%2==0:
        print(n[i],end=' ')
'''

'''
s='code123'
l=0
n=0
for i in s:
    if i.isdigit():
        n+=1
    elif i.isalpha():
        l+=1
print(l,n)
        
'''
