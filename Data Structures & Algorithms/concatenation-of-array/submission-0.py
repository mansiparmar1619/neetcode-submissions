class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[]
        for i in range(len(nums)):
            ans=nums+nums
        return ans
            
        