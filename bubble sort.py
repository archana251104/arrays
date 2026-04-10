def createintarr():
    l1=[]
    while True:
        try:
            n=int(input("enter the val: "))
            l1.append(n)
        except Exception as e:
            return l1

def bubblesort(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        # repeatative comparision with neighbouring ele
        for j in range(0,(n-1-i)):
            if arr[j]>arr[j+1]:
                arr[j+1],arr[j]=arr[j],arr[j+1]

arr=createintarr()
print("original array: " , arr)
bubblesort(arr)
print("bubble sorted",arr)