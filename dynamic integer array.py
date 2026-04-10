#WAP to create a dynamic integer array
def createinarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        try:
            num=int(input("enter a num"))
            arr.append(num)
        except Exception as e:
            return arr
arr=createinarr()
print("created array",arr)
