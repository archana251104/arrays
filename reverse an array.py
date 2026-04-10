#wap to reverse an array without taking third variable
def creatintarr():
    l1=[]
    while True:
        try:
            n=int(input("enter the val: "))
            l1.append(n)
        except Exception as e:
            return l1

def reversearr(arr):
    i,j=0,len(arr)-1
    while i < j:
        arr[i],arr[j]=arr[j],arr[i]
        j=j-1
        i=i+1

arr=creatintarr()
print("original array",arr)
reversearr(arr)
print("reversed array",arr)
