class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        res = [False, False, False]

        for triplet in triplets:
            if all([triplet[0] <= target[0], triplet[1] <= target[1], triplet[2] <= target[2]]):
                for i in range(3):
                    if triplet[i] == target[i]:
                        res[i] = True
        
        return all(res)