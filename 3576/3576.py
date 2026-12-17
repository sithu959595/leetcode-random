class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        def helper(target,kk,arr):
            for i in range(len(arr)-1):
                cur=arr[i]
                if(cur==target):
                    if(kk==0):
                        return False
                    kk-=1
                    arr[i]=arr[i]*-1
                    arr[i+1]=arr[i+1]*-1
            for j in range(len(arr)):
                if(arr[j]==(target)):
                    return False
            return True

        return helper(-1,k,nums[:]) or helper(1,k,nums[:])