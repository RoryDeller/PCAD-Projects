class QueueError(IndexError):
    pass


class Queue:
    def __init__(self):
        self.queue = []

    def put(self, elem):
        self.queue.insert(0, elem)

    def get(self):
        if len(self.queue) > 0:
            first_out = self.queue[-1]
            del self.queue[-1]
            return first_out
        else:
            raise QueueError


class SuperQueue(Queue):
    def isempty(self):
        return len(self.queue) == 0     # No needed to write a constructor as it defaults to fallback on its parent class's constructor
                                        # A child class constructor allows shadowing of superclass data
                                        # Methods can be shadowed by default hence no seperate constructor is required
    


que = SuperQueue()
que.put(1)
que.put("dog")
que.put(False)
for i in range(4):
    if not que.isempty():
        print(que.get())
    else:
        print("Queue empty")
    