class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_in = []

        for i, num in enumerate(nums):
            if num == 0:
                zero_in.append(i)

        temp_array = [0] * len(nums)
        if len(zero_in) >= 2:
            return temp_array
        elif len(zero_in) == 1:
            product = 1
            for i in nums:
                if i != 0:
                    product *= i
            temp_array[zero_in[0]] = product
            return temp_array
        else:
            product = 1
            for i in nums:
                product *= i
            temp_array = []
            return [int(product/num) for num in nums]  
            
