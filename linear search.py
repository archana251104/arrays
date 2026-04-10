def createarray():
    arr=[]
    print("Enter the values into the array to be created")
    while True:
        try:
            n=int(input("Enter num:"))
            arr.append(n)
        except Exception as e:
            return arr
def linearsearch(arr,target):
    n=len(arr)
    for i in range(0,n-1):
        if arr[i]==target:
            return True,i
        return False,-1
arr=createarray()
print(arr)
target=int(input("Enter target elements to be searched: "))
flag,index=False,-1
for i in range(0,len(arr)):
    if arr[i]==target:
        flag=True
        index=i
        break
if flag:
    print(f"The {target} element found at index {index}.")
else:
    print(f"The {target} element not found")