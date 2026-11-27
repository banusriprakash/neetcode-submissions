class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        ans=nums1+nums2
        ans.sort()
        mid=int(len(ans)/2)

        if len(ans)%2==0:
            return float((ans[mid]+ans[mid-1])/2)

        return float(ans[mid])
        