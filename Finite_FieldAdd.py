def addfinite_field(a: int, b: int, p: int) -> int:
    """
    Function calculates the sum of two numbers
    in a finite field
        1. p limit
        2. a and b the values
    """

    assert 0 <= a < p, 'The number exceed the limit'
    assert 0 <= b < p, 'The number exceed the limit'
    res = (a + b) % p
    return res

try:
    # User enters the value and the set up the limit 
    a = int(input('Enter a number: '))
    b = int(input('Enter a second number: '))
    p = int(input('Enter the limit: '))

    res = addfinite_field(a, b, p)
    print(res)
except ValueError as e:
    print(f'Input Error: {e}')
except Exception as e:
    print(f'System Error: {e}')