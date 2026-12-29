'''l=[[1,2,3],{1,2,3},(1,2,3),{'name':'hemanth'}]
print(l)
#list accept all types in it
t=([1,2,3],{1,2,3},(1,2,3),{'name':'hemanth'})
print(t)
#tuple accept all types in it
s={(1,2,3)}
print(s)
#cant take list,set,dict in set except tuple
d={[1,2,3],{1,2,3},(1,2,3),{'name':'hemanth'}}
print(d)
ord('a')'''

x=[1,2,3,4,7,9,8]
t=[]
'''for i in range(len(x)):
    if i%2!=0 and x[i]%2!=0:
        t.append(i)
    i+=2
print(t)'''


for i in range(len(x)-1,-1,-1):
    if i%2==0 and x[i]%2!=0:
        t.append(i)
print(t)
