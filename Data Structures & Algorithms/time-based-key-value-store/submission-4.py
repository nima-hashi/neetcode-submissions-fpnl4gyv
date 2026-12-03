class TimeMap:

    def __init__(self):

        self.hm = {} # {alice: [(1, happy), (2:hey), ]}
        
    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.hm:
            self.hm[key] = []
        self.hm[key].append((timestamp, value))
        
    def get(self, key: str, timestamp: int) -> str:

        values = self.hm.get(key, [])
        if not values:
            return ""
        
        l = 0
        r = len(values) - 1

        while l <= r:
            mid = l + ((r-l) // 2)
            if values[mid][0] == timestamp:
                return values[mid][1]
            if values[mid][0] > timestamp:
                r = mid - 1
            else:
                l = mid + 1
        
        return values[l-1][1] if (l>0) else ""