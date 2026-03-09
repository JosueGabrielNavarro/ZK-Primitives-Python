# We create the main function that make the "division"
# Or undoing multiplication
def divfinite_field(a: int, b: int, p: int) -> int:
    """
    Finite Field Division:
    Receive 3 inputs:
        1. a and b the numbers to divide
        2. p the limit of the finite field
    """

    # Now is time to handle the exceptions here
    assert a < p, 'Number exceed the limit set up'
    assert b < p, 'Number exceed the limit set up'
    assert b != 0, "We can't divide by 0"

    # Is time to find the inverso of b
    inv = pow(b, p - 2, p)
    return (a * inv) % p    

try:
    # We ask the user fo the information
    a = int(input('Please enter a number: '))
    b = int(input('Please enter a second number: '))
    p = int(input('Please set up the limit: '))

    # We call the function and take the result:
    res = divfinite_field(a, b, p)
    print(res)
    
    # We handle with the exceptions
    # Ej: User enters letters instead of numbers
except ValueError as e:
    print(f'Input Error: {e}')
except Exception as e:
    print(f'System Error: {e}')