#WAP to create a dynamic character array
def createchrarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        n=input("enter a char: ")
        if n == "":
            return arr
        arr.append(n[0])
arr=createchrarr()
print("created array",arr)
