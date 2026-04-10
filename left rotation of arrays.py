#wap to rotate the given array towards LHS for "k" number of times.
def creatintarr():
    l1=[]
    while True:
        try:
            n=int(input("enter the val: "))
            l1.append(n)
        except Exception as e:
            return l1
        
def revarr(arr,i,j):
    while i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i=i+1
        j=j-1

# left rotation
def leftarr(arr,k):
    n=len(arr)
    if k >= n:
        k = k % n
    #step1
    revarr(arr,0,(k-1))
    #step 2
    revarr(arr,k,(n-1))
    #step3
    revarr(arr,0,(n-1))

arr=creatintarr()
k=int(input("enter k: "))
print("original val ",arr)
leftarr(arr,k)
print("left rotation",arr)