class MaxHeap:
    def __init__(self, nums):
        self.heap = self.max_heapify(nums)

    def push(self, num):
        self.heap.append(num)

        i = len(self.heap) - 1

        while i > 1 and self.heap[i] > self.heap[i // 2]:
            tmp = self.heap[i]
            self.heap[i] = self.heap[i//2]
            self.heap[i//2] = tmp
            i = i // 2
    
    def pop(self):
        if len(self.heap) <= 1:
            return None
        
        res = self.heap[1]
        if len(self.heap) == 2:
            return self.heap.pop()
        
        self.heap[1] = self.heap.pop()

        i = 1
        while i*2 < len(self.heap):
            left = i*2
            right = i*2 + 1
            biggest = left

            if right < len(self.heap) and self.heap[left] < self.heap[right]:
                biggest = right
            
            tmp = self.heap[i]
            self.heap[i] = self.heap[biggest]
            self.heap[biggest] = tmp
            i = biggest
        
        return res


    @staticmethod
    def max_heapify(nums: list[int]):
        heap = [0] + nums

        cur = (len(heap)-1) // 2

        while cur > 0:
            i = cur
            while i * 2 < len(heap):
                left = i * 2
                right = i * 2 + 1
                biggest = left

                if right < len(heap) and heap[left] < heap[right]:
                    biggest = right
                
                if heap[biggest] > heap[i]:
                    tmp = heap[i]
                    heap[i] = heap[biggest]
                    heap[biggest] = tmp
                    i = biggest
                else:
                    break
            cur -= 1        
        return heap

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = MaxHeap(stones)
        
        print(heap.heap)
        while len(heap.heap) > 2:
            first = heap.pop()
            print(heap.heap)
            second = heap.pop()
            print(heap.heap)

            if first != second:
                heap.push(abs(first-second))
            print(heap.heap)
        
        if len(heap.heap) == 1:
            return 0
        else:
            return heap.heap[1]
        
        