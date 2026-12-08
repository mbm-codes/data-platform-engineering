import heapq

class TaskQueue:

    def __init__(self):
        self.queue = []
        self.sequence = 0
    
    def push(self, task, priority):
        heapq.heappush(
            self.queue,
            (-priority, self.sequence, task)
        )
        self.sequence += 1
    
    def pop(self):
        if not self.queue:
            return None
        return heapq.heappop(self.queue)[2]


