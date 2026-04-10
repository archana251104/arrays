#insertion sort
def createintarr():
    l1=[]
    while True:
        try:
            n=int(input("enter the val: "))
            l1.append(n)
        except Exception as e:
            return l1

def insertionsort(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        # repeatative comparision with neighbouring ele
        for j in range((i+1),0,-1):
            if arr[j]<arr[j-1]:
                arr[j-1],arr[j]=arr[j],arr[j-1]

arr=createintarr()
print("original array: " , arr)
insertionsort(arr)
print("insertion sorted",arr)