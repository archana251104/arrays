#Second largest element
def createintarr():
    print("Enter the ele's into the array")
    arr=[]
    while True:
        try:
            n=int(input("enter the num:"))
            arr.append(n)
        except Exception as e:
            return arr

def findseclargest(arr):
    maxEle,maxEleInd= -2 ** 31,-1
    secmaxEle,secmaxEleInd= -2 ** 31,-1
    for i in range(0,len(arr)):
        if maxEle < arr[i]:
            secMaxEle=maxEle
            secMaxEleInd=maxEleInd
            maxEle=arr[i]
            maxEleInd=i
        elif maxEle !=arr[i] and secMaxEle < arr[i]:
            secMaxEle=arr[i]
            secMaxEleInd=i
    return [maxEle,maxEleInd,secMaxEle,secMaxEleInd]
l1=createintarr()
print("Original array:",l1)
res=findseclargest(l1)
print(f"MaxEle:{res[0]},index:{res[1]}")
print(f"secMaxEle:{res[2]},index:{res[3]}")