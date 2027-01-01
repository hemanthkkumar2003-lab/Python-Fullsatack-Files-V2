##a=[1,2,3,4]
##b=[]
##if 1 in a:
##    b.append('True')
##if 'True' in b:
##    print('t')
##else:
##    print('f')
##b.pop()
##print(b)

##i=1
##j=1
##while i<=2:
##    while j<=2:
##        print('sampu',end=' ')
##        j+=1
##    i+=1
##    print()


##n=int(input())
##for i in range(n):
##    for j in range(i+1):
##        print('*',end=' ')
##    print()


##
##for i in range(1,5):
##    for j in range(i):
##        print('*',end='')
##    print()



##n=int(input())
##for i in range(n,0,-1):
##    for j in range((n-i)+1):
##        print('*',end=' ')
##    print()
##


##n=int(input())
##i=n
##while i>0:
##    j=0
##    while j<n-i+1:
##        print('*',end=' ')
##        j+=1
##    print()
##    i-=1


for i in range(1,3):
    for j in range(2,9,2):
        print(i*j,end=' ')
    print()
