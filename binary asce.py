#binary asc sort
def createintarr():
    l1=[]
    while True:
        try:
            n=int(input("enter the val: "))
            l1.append(n)
        except Exception as e:
            return l1
        
def binarysearch(arr,target):
    start,end=0,len(arr)-1

    while start <= end:
        mid=(start+end)//2
        if target == arr[mid]:
            return mid
    

    #probability logic
        if target < arr[mid]:
            end=mid-1
        else:
            start=mid+1
    return -1


print("enter the elements in ascending order: ")
arr=createintarr()
target=int(input("enter the num to be searched: "))
print("original array: " , arr)
res=binarysearch(arr,target)
if res == -1:
    print(f"{target} is not present ")
else:
    print(f"{target} is present")