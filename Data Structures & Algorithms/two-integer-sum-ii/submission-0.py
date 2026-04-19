class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        for index1, num1 in enumerate(numbers):
            diff = target - num1
            
            low=0
            high=len(numbers)-1
            mid=0
            while low <= high:
                mid = (high+low)//2
                if numbers[mid] < diff:
                    low = mid + 1
                elif numbers[mid] > diff:
                    high = mid - 1
                else:
                    if index1 != mid:
                        return [index1+1, mid+1]
            
