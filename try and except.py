num=input("enter the num: ")
print(type(num))
print(num)
print("=================")


#for empty string(for white spaces)
try: 
    num=int(input("enter the num: "))
    print(type(num))
    print(num)
except Exception as e:
    print("invalid input")