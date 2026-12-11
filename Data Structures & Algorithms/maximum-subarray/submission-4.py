class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]   
        sum_ = nums[0]
        
        for i in range(1,len(nums)):
            num = nums[i] 
            sum_ = max(num, sum_+num)
            res = max(res, sum_)
                
        return res

         


