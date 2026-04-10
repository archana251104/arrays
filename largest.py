#WAP to find the largest element in the given array 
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

def findmax(arr):
    maxEle , maxEleIndex = -2**31 , -1
    for i in range(0,len(arr)):
        if maxEle < arr[i]:
            maxEle = arr[i]
            maxEleIndex=i
    return maxEle , maxEleIndex
    
arr=createinarr()
print("created array",arr)
res,res1=findmax(arr)
print(f"the largest element found is:{res} at index {res1}")
    
     
