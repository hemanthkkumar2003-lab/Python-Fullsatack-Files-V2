a=input().strip()
b=input().strip()
l=len(b)
c=0
for j in range(len(a)):
    if a[j]==b[0]:
        if a[j:j+l]==b:
            c+=1
    else:
        j+=1
print(c)
