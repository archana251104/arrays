l1=[]
print(len(l1))
# print(l1[0])
# l1[0]=100
l1.append(10)
l1.append(-5)
l1.append([10,20,30])
l2=[25,50,80]
print(l2)
l1.append(l2)
print(l1)
l2[0]=60
l1[3][2]=90
print(l2)
print(l1)