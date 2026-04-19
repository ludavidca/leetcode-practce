class MinHeap:
    def __init__(self, nums):
        self.heap = self.min_heapify(nums)
    
    def pop(self):
        if len(self.heap) == 1:
            return None
        elif len(self.heap) == 2:
            return self.heap.pop()
        
        res = self.heap[1]

        self.heap[1] = self.heap.pop()

        i = 1
        
        while 2*i < len(self.heap):
            left = 2*i
            right = 2*i + 1
            smallest = left
            
            if right < len(self.heap) and self.heap[left] > self.heap[right]:
                smallest = right
            
            if self.heap[i] > self.heap[smallest]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[smallest]
                self.heap[smallest] = tmp
                i = smallest
            else:
                break

        return res
    
    @staticmethod
    def min_heapify(nums):
        heap = [0] + nums
        
        cur = (len(heap) -1) //2
        
        while cur > 0:
            i = cur
            
            while 2*i < len(heap):
                left = 2*i
                right = 2*i + 1
                smallest = left

                if right < len(heap) and heap[right] < heap[left]:
                    smallest = right
                
                if heap[i] > heap[smallest]:
                    tmp = heap[i]
                    heap[i] = heap[smallest]
                    heap[smallest]=tmp
                    i = smallest
                else:
                    break
            
            cur -= 1

        return heap
 
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = MinHeap(nums)
        while len(heap.heap) > k+1:
            heap.pop()
            print(heap.heap)
        
        return heap.heap[1]
        