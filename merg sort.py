#program of merge sort
def createint():
    print("enter the elements into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("enter the val1: "))
            array.append(n)
        except Exception as e:
            return array
        
def mergesortmerging(arr,start,mid,end):
    res=[]
    i,j=start,mid+1
    
    for k in range(0,(mid+end)+1):
        if i <= mid and  j <= end:
            if arr[i] < arr[j]:
                res.append(arr[i])
                i+=1
            else:
                res.append(arr[j])
                j+=1
        else:
            if i <= mid:
                res.append(arr[i])
                i+=1
            elif j <= end:
                res.append(arr[j])
                j+=1

#to update res[] and into arr[]
    for k in range(0,len(res)):
        arr[start] = res[k]
        start+=1

def mergesortdivision(arr,start,end):
    if start >= end:
        return
    
    mid=(start+end)//2
    #LHS
    mergesortdivision(arr,start,mid)
    #RHS
    mergesortdivision(arr,(mid+1),end)
    #2 step start merging
    mergesortmerging(arr,start,mid,end)
        

arr=createint()
print("original array",arr)
mergesortdivision(arr,0,len(arr)-1)
print("sorted array",arr)