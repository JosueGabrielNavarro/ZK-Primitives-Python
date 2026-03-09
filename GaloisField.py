# Addition (Wrap around a clock)
def finiteAdd(a: int, b: int, p: int) -> int:
    """
    Addition Calculator in a Galois Field
    Enter the numbers (a,b) and set up the field (p) 
    """
    assert a < p, 'Number exceed the field'
    assert b < p, 'Number exceed the field'
    return (a + b) % p

# Subtraction (Go backward around the clock)
def finiteSub(a: int, b: int, p: int) -> int:
    """
    Substraction Calculator in a Galois Field
    Enter the numbers (a,b) and set up the field (p)
    """
    assert a < p, 'Number exceed the field'
    assert b < p, 'Number exceed the field'
    return (a - b) % p

# Multiplication (Spin the clock super fast)
def finiteMul(a: int, b: int, p: int) -> int:
    """
    Multiplication Calculator in a Galois Field
    Enter the numbers (a,b) and set up the field (p)
    """
    assert a < p, 'Number exceed the field'
    assert b < p, 'Number exceed the field'
    return (a * b) % p

# Division (Find the inverse, then multiply)
def finiteDiv(a: int, b: int, p: int) -> int:
    """
    Division Calculator in a Galois Field
    Enter the numbers (a,b) and set up the field (p)
    """
    assert a < p, 'Number exceed the field'
    assert b < p, 'Number exceed the field'
    assert b != 0, 'We cannot divide by zero'
    inv = pow(b, p - 2, p) # Fermat's Little Theorem
    return (a * inv) % p