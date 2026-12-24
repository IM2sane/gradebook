def log(func):
    def wrapper(*args, **kwargs):
        print(f"the function run is :'{func.__name__}' with arguments:{args}")
        result=func(*args, **kwargs)
        return result
    return wrapper
if __name__ == '__main__':
    @log
    def add(a,b):
        r=a+b
        return r
    total=add(1,2)
    print(total)
