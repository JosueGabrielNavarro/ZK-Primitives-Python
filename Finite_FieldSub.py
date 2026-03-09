def subfinite_field(a: int, b: int, p: int) -> int:
    """
    Finite Field Substraction,
    Takes two numbers and substract them within a finit field:
        1. a and b being the numbers to be substracted
        2. p being the limit
    """

    assert a < p, 'Number exceed limit set up'
    assert b < p, 'Number exceed limit set up'
    return (a - b) % p

try:
    # User enters numbers and set up the limit for the substraction
    a = int(input('Please enter a number: '))
    b = int(input('Please enter a second number: '))
    p = int(input('Please set up the limit: '))

    res = subfinite_field(a, b, p)
    print(res)

except ValueError as e:
    print(f'Input Error: {e}')
except Exception as e:
    print(f'System Error: {e}')