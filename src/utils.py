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
    if not args:
        return 0
    if len(args) == 1:
        return args[0]
    
    result = args[0]
    for num in args[1:]:
        result -= num
    return result