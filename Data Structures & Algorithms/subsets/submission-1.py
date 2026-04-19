class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        # function for recursion

        def find_nums(c_list: List[int], c_left: List[int]): 
            if not c_left:
                return
            
            for c in c_left:
                if c_list and c_list[-1] > c:
                    continue
                else:
                    temp_list = c_list.copy()
                    temp_left = c_left.copy()
                    temp_list.append(c)
                    temp_left.remove(c)

                    res.append(temp_list)

                    find_nums(temp_list, temp_left)        

        find_nums([], nums)

        return res