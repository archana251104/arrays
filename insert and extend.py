l3=[10,20,30]
print(l3)
l3[1]
print(l3)
l3.insert(1,111)
l3.insert(0,25)
l3.insert(255,300)
l3.insert(4,"abc")
print(l3)
l4=[2,4]
print(l4)
print(l3)
l3.extend(l4)
l4[0]=33
l3[8]=12
print(l4)
print(l3) 



print("===========================")
num=input("enter the num:")
print(type(num))
print(num)

num=int(input("enter the num:"))
print(type(num))
print(num)