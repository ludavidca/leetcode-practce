

class MinHeap:
    def __init__(self, nums: list[int]):
        self.heap = self.heapify_min(nums)

    
    def pop(self):
        if len(self.heap) <= 1:
            return None
        
        res = self.heap[1]
        if len(self.heap) == 2:
            self.heap.pop()
            return res
        
        self.heap[1] = self.heap.pop()
        i = 1

        while 2*i < len(self.heap):
            if 2*i + 1 < len(self.heap) and self.heap[i] > self.heap[2*i+1] and self.heap[2*i+1] < self.heap[2*i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i+1]
                self.heap[2*i+1] = tmp
                i = 2*i+1
            elif self.heap[i] > self.heap[2*i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i]
                self.heap[2*i] = tmp
                i = 2*i
            else:
                break
        
        return res

    def add(self, num: int):
        self.heap.append(num)
        i = len(self.heap) - 1

        while i > 1 and self.heap[i] < self.heap[i//2]:
            tmp = self.heap[i]
            self.heap[i] = self.heap[i//2]
            self.heap[i//2] = tmp
            i = i // 2
        
        return

    @staticmethod
    def heapify_min(nums: list[int]):
        if not nums:
            return [0]
            
        nums.append(nums[0])
        heap = nums.copy()
        
        cur = (len(heap)-1)//2

        while cur > 0:
            i = cur
            while 2*i < len(heap):
                if (2*i + 1 < len(heap) and heap[i] > heap[2*i+1] and heap[2*i+1] < heap[2*i]):
                    tmp = heap[i]
                    heap[i] = heap[2*i+1]
                    heap[2*i+1] = tmp
                    i = 2*i+1
                elif heap[i] > heap[2*i]:
                    tmp = heap[i]
                    heap[i] = heap[2*i]
                    heap[2*i] = tmp
                    i = 2*i
                else:
                    break
                print("Min_heapn applied", cur, heap)

            cur -= 1
        return heap

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap, self.k = MinHeap(nums), k
        while len(self.heap.heap) > self.k + 1:
            self.heap.pop()

    def add(self, val: int) -> int:
        self.heap.add(val)
        while len(self.heap.heap) > self.k + 1:
            self.heap.pop()
        print(self.heap.heap)
        
        if len(self.heap.heap) <= 1:
            return None
        else:
            return self.heap.heap[1]
