import time

def timer(input_func):
    def output_func():
        print(" -> Function started")
        start = time.time()
        input_func()
        end = time.time()
        print(f" -> Function finished in {end - start:.2f} seconds")
    return output_func

@timer
def slow_function():
    time.sleep(1)
    print("I am working!")

slow_function()

