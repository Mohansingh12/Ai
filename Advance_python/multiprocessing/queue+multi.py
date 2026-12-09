from multiprocessing import Process, Queue
def data(q,value_):
    value_+=1
    q.put(value_)
if __name__ == '__main__':
    queue = Queue()
    value=0
    p=Process(target=data,args=(queue,value))
    p.start()
    p.join()
    print(queue.get())