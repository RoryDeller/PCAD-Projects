class AnotherError(IndexError):   
    pass

class QueueError(IndexError):     # When making this subclass, no siblings now can inherit the same superclass IndexError
    pass                        
    


class Queue:
    def __init__(self):
        self.__queue = []

    def put(self, elem):
        self.__queue.insert(0, elem)

    def get(self):
        if len(self.__queue) > 0:
            first_out = self.__queue[-1]
            del self.__queue[-1]
            return first_out
        else:
            raise QueueError        # Instead of an extra try/catch block, use a subclass to raise our own exception
                                    # raising our own written exceptions allows more ideas in handling thrown data than a standard branch




que = Queue()
que.put(1)
que.put("dog")
que.put(False)

try:
    for i in range(4):
        print(que.get())    
except:                             # If the block explicitly mismatches the raised exception, python runs its default handler
    print("Queue error")            # try/catch included to handle our raised exception to finish runtime

    