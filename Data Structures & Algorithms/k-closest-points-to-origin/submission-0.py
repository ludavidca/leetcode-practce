class MaxHeap:
    def __init__(self, points):
        self.heap = self.max_heapify(points)

    def pop(self):
        if len(self.heap) == 1:
            return None
        elif len(self.heap) == 2:
            return self.heap.pop()[1]
        
        res = self.heap[1][1]

        self.heap[1] = self.heap.pop()

        i = 1
        while i*2 < len(self.heap):
            left = i * 2
            right = i * 2 + 1
            biggest = left

            if right < len(self.heap) and self.heap[right][0] > self.heap[left][0]:
                biggest = right
            
            if self.heap[i][0] < self.heap[biggest][0]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[biggest]
                self.heap[biggest] = tmp
                i = biggest
            else:
                break
        return res

    @staticmethod
    def max_heapify(points: List[List[int]]):
        heap = [[0,[0,0]]]
        for point in points:
            print(point)
            dist = ((point[0])**2 + (point[1])**2) ** 0.5            
            mod_data = [dist, point]
            heap.append(mod_data)
        
        cur = (len(heap)-1) // 2
        
        while cur > 0:
            i = cur
            while i * 2 < len(heap):
                left = i * 2
                right = i * 2 + 1
                biggest = left

                if right < len(heap) and heap[right][0] > heap[left][0]:
                    biggest = right
                
                if heap[i][0] < heap[biggest][0]:
                    tmp = heap[i]
                    heap[i] = heap[biggest]
                    heap[biggest] = tmp
                    i = biggest
                else:
                    break
            cur -= 1
        return heap


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = MaxHeap(points)

        print(heap.heap)

        while len(heap.heap) > k + 1:
            x = heap.pop()
            print(x)
        
        print(heap.heap)

        if len(heap.heap) <= 1:
            return None
        else:
            return [node[1] for node in heap.heap[1:]]