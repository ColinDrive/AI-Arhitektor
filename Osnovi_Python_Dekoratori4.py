def star(input_func):
    def output_func():
        print("*******************")
        input_func()
        print("*******************")
    return output_func

@star
def hello():
    print("Hello AI Architect!")

hello()