class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dic={}

        for v in nums:
            dic[v]=dic.get(v,0)+1

        
        for k,v in dic.items():
            if v>1:
                return k
        return 0
        