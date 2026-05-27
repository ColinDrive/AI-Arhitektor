def make_greeter(name):
    def new_make(message):
        return f"Hello, {name}! {message}"
    
    return new_make
    
mf = make_greeter("Alex")


print(mf("Ok"))