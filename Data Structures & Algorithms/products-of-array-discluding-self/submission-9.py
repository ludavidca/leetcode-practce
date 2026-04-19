class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # calculate the product that is to the left or the right at a given index
        left_product = [1] * len(nums)
        right_product = [1] * len(nums)

        for i in range(len(nums)):
            if i > 0:
                left_product[i] *= (nums[i-1]*left_product[i-1])
        
        for i in range(len(nums)-1, -1, -1):
            if i < (len(nums)-1):
                right_product[i] *= (nums[i+1]*right_product[i+1])
        
        res = []

        for i in range(len(nums)):
            res.append(left_product[i]*right_product[i])
        
        return res
