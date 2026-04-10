# second smallest element
def createintarr():
    print("Enter the ele's into the array")
    arr=[]
    while True:
        try:
            n=int(input("enter the num:"))
            arr.append(n)
        except Exception as e:
            return arr

def findsecsmallest(arr):
    minEle,minEleInd= 2 ** 31,-1
    secminEle,secminEleInd= 2 ** 31,-1
    for i in range(0,len(arr)):
        if minEle > arr[i]:
            secMinEle=minEle
            secMinEleInd=minEleInd
            minEle=arr[i]
            minEleInd=i
        elif minEle !=arr[i] and secMinEle > arr[i]:
            secMinEle=arr[i]
            secMinEleInd=i
    return [minEle,minEleInd,secMinEle,secMinEleInd]
l1=createintarr()
print("Original array:",l1)
res=findsecsmallest(l1)
print(f"MinEle:{res[0]},index:{res[1]}")
print(f"secMinEle:{res[2]},index:{res[3]}")