'''a=[[1,'phn'],[2,'fsdgd'],[3,'khsbef']]
print(a[0])
print(a[0][1])'''


'''a={101:['john',540],102:['ram',240]}
print(a.keys())
print(a.values())
print(a[101][0])'''


a={101:{'name':'paul','email':'abc124@gmail.com'},102:{'name':'hero','email':'bca34@gmail.com'}}
for i in a:
    print(a[i]['email'])
    print(a[101]['name'])
