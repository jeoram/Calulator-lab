"""
Calculator utility functions
"""


def add(*args):
    """
    Add an unlimited number of parameters.
    
    Args:
        *args: Numbers to add together
        
    Returns:
        float: Sum of all arguments
    """
    print(f"[ADD] Adding {len(args)} numbers")  # Partner A improvement
    if not args:
        return 0
    return sum(args)


def subtract(*args):
    """
    Subtract an unlimited number of parameters from the first one.
    
    Args:
        *args: Numbers where first is the starting value, rest are subtracted
        
    Returns:
        float: Result of subtraction
    """
    print(f"[SUBTRACT] Subtracting {len(args)-1} numbers from {args[0] if args else 0}")  # Partner B improvement
    if not args:
        return 0
    if len(args) == 1:
        return args[0]
    
    result = args[0]
    for num in args[1:]:
        result -= num
    return result


def multiply(*args):
    """
    Multiply an unlimited number of parameters.
    
    Args:
        *args: Numbers to multiply together
        
    Returns:
        float: Product of all arguments
    """
    if not args:
        return 0
    
    result = 1
    for num in args:
        result *= num
    return result


def divide(*args):
    """
    Divide the first parameter by all subsequent parameters.
    
    Args:
        *args: Numbers where first is dividend, rest are divisors
        
    Returns:
        float: Result of division
        
    Raises:
        ZeroDivisionError: If any divisor is zero
        ValueError: If less than 2 arguments provided
    """
    if len(args) < 2:
        raise ValueError("Division requires at least 2 arguments")
    
    result = args[0]
    for num in args[1:]:
        if num == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result /= num
    return result