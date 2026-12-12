def square(number):
    if number <= 0 or number >= 65:
          raise ValueError("square must be between 1 and 64")
    else :
        return 2 ** (number - 1)

      
        

def total():
    l= 0
    for i in range(64):
        l += 2 ** i
    return l
