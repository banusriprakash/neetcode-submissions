class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dic=set()

        for v in nums:
            if v in dic:
                return v
            dic.add(v)

    
        return 0
        