'''x=['john','python','java','oracle']
#['JohN','PythoN','JavA','OraclE']
#['nhoj','nohtyp','avaj','elcaro']
#['oracle','java','python','john'] without using reverse method.
#ooaaoae vowels from the list
v=['a','e','i','o','u']
y=[i[0:-1].title()+i[-1].title() for i in x]
y=[i[::-1] for i in x]
rs=[]
z=[i[::-1] for i in range(len(x)) rs.append(x[i])]
print(y)'''


'''y=[1,7,9,4,2,1,7,9,]#remove duplicate fro list
#o/p - [4,2]
for i in range(len(y)):
    if y.count(i)>1:
        y.remove(i)
        print(i)'''
n1='heart'
n2='earth'
for i in range(len(n1)):
    if len(n1)==len(n2):
        if n1[i] in n2:
        print('anagram')
    else:
        print('not')
