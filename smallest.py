#WAP to find the smallest element in the given array 
print(-2**31)   #maximum element value
#WAP to create a dynamic integer array
def createinarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        try:
            num=int(input("enter a num: "))
            arr.append(num)
        except Exception as e:
            return arr

def findmin(arr):
    minEle , minEleIndex = 2**31 , -1
    for i in range(0,len(arr)):
        if minEle > arr[i]:
            minEle = arr[i]
            minEleIndex=i
    return minEle , minEleIndex
    
arr=createinarr()
print("created array",arr)
res,res1=findmin(arr)
print(f"the largest element found is:{res} at index {res1}")
    
     
