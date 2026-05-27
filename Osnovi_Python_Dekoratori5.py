def star(input_func):
    def output_func():
        print("Start function...")
        input_func()
        print("Function finished!")
    return output_func

@star
def hello():
    print("Hello from AI Architect!")

hello()