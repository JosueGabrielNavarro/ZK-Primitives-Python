def mulfinite_field(a: int, b: int, p: int) -> int:
    """
    Finite Field Multiplication
    Receive 3 inputs:
        1. a and b the numbers we're going to multiply
        2. p the limit of out field
    """
    
    assert a < p, 'Number exceed the limit set up'
    assert b < p, 'Number exceed the limit set up'
    return (a * b) % p


try:
    a = int(input('Please enter a number: '))
    b = int(input('Please enter a second number: '))
    p = int(input('Please enter the limit: '))

    res = mulfinite_field(a, b, p)
    print(res)

except ValueError as e:
    print(f'Input Error: {e}')
except Exception as e:
    print(f'System Error: {e}')