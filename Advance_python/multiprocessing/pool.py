from multiprocessing import Pool


def fun(n):
    return n*n

if __name__ == '__main__':
    arr=[4,5,6,7,8]
    with Pool(2) as p:
        result= p.map(fun,arr)

        print(result)