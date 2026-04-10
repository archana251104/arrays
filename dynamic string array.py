#WAP to create a dynamic string array
def createstrarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        num=input("enter a str: ")
        if num == "":
            return arr
        arr.append(num)
arr=createstrarr()
print("created array",arr)
