from multiprocessing import Process
import time

def table(n):
    for i in range(1,11,1):
        time.sleep(1)
        print(i * n)

if __name__ == '__main__':

    process_1 =Process(target=table,args=(5,))
    process_2 =Process(target=table,args=(10,))

    process_1.start()
    process_2.start()
    process_1.join()
    process_2.join()
