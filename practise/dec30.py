#TO REMOVE ITEMS FROM D WHEN LENGHT GREATER THAN 4
'''
d={'sasi':67,'johnnn':89,'paulll':56}
names=list(d.keys())
for i in names:
    if len(i)>4:
        d.pop(i)
print(d)
'''
'''
d={'sasi':67,'johnnn':89,'paulll':56}
empty={}
for k,v in d.items():
    empty[v]=k
print(empty)
'''
'''
a='codegnan'
d=[]
for i in a:
    if i.isalpha() and i not in d:
        print(i,a.count(i),end=',')
'''
'''
n='free'
d={}
for i in n:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
'''
