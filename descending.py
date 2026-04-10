#selection sort Descending
def createintarr():
    print("Enter the ele's into the array")
    arr=[]
    while True:
        try:
            n=int(input("enter the num:"))
            arr.append(n)
        except Exception as e:
            return arr

def selectionsortdes(arr):
    n=len(arr)
    for i in range(0,n-1):
        actualInd=((n-1)-i)
        minEle,minEleInd= 2 ** 31,-1
        for j in range(0,(n-i)):
            if minEle > arr[j]:
                minEle=arr[j]
                minEleInd=j
        arr[actualInd],arr[minEleInd]=arr[minEleInd],arr[actualInd]
l2=createintarr()
print("Original Array:",l2)
selectionsortdes(l2)
print("Array sorted in Descending order",l2)