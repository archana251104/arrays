#Selection sort Ascending
def createintarr():
    print("Enter the ele's into the array")
    arr=[]
    while True:
        try:
            n=int(input("enter the num:"))
            arr.append(n)
        except Exception as e:
            return arr

def selectionsortasc(arr):
    n=len(arr)
    for i in range(0,n-1):
        actualInd=((n-1)-i)
        maxEle,maxEleInd= -2 ** 31,-1
        for j in range(0,(n-i)):
            if maxEle < arr[j]:
                maxEle=arr[j]
                maxEleInd=j
        arr[actualInd],arr[maxEleInd]=arr[maxEleInd],arr[actualInd]
l1=createintarr()
print("Original Array:",l1)
selectionsortasc(l1)
print("Array sorted in Ascending order",l1)