def make_counter():
    c = 0
    
    def new_make():
        nonlocal c
        c = c + 1
        return c
    
    return new_make
    

rt = make_counter()

print(rt())
print(rt())