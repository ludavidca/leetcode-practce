class TimeMap:

    def __init__(self):
        self.storage = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.storage:
            self.storage[key] = []
        self.storage[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        current_dict = self.storage.get(key, [])
        l, r = 0, len(current_dict)-1
        res = ""
        while l <= r:
            m = (l+r)//2
            if current_dict[m][0] <= timestamp:
                res = current_dict[m][1]
                l = m+1
            else:
                r = m-1
            
        return res

