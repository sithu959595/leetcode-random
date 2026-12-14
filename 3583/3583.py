class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        front={}
        back={}
        res=0
        MOD=(10**9)+7
        for each in nums:
            if(each not in front):
                front[each]=0
            front[each]+=1
        for i in range(len(nums)-1,-1,-1):
            cur=nums[i]
            target=cur*2
            front[cur]-=1
            if(front[cur]==0):
                del front[cur]
            if(target in back and target in front):
                res+=front[target]*back[target]
            if(cur not in back):
                back[cur]=0
            back[cur]+=1
        return res%MOD