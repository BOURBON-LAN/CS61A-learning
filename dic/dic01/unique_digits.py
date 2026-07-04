
"""def unique_numbers(n):
    "return the number of unique digits in positive integer n "
    assert n >= 0 and type(n)==int ,'n must be a positive integer '
    unique_num = 0
    while n > 0 :
        last_digits = n % 10
        if not has_digits(n,last_digits):
            unique_num +=1
    return unique_num   
        
def has_digits (n, k ):
    "Return whether k is a unique number in n.
    >>> has_digits(10,1)
    True
    >>> has_digits(12,7)
    False"
    assert k >=0 and k < 10
    while n > 0 :
        last= n %10
        n = n // 10 
        if last == k:
            return True
    return False

unique_numbers(1234123)"""

def unique_digits(n):
    """Return the number of unique digits in positive integer n.

    >>> unique_digits(8675309) # All are unique
    7
    >>> unique_digits(13173131) # 1, 3, and 7
    3
    >>> unique_digits(101) # 0 and 1
    2
    """
    unique = 0
    while n > 0:
        last = n % 10
        n = n // 10
        if not has_digit(n, last):
            unique += 1
    return unique

# Alternate solution
def unique_digits_alt(n):
    unique = 0
    i = 0
    while i < 10:
        if has_digit(n, i):
            unique += 1
        i += 1
    return unique

def has_digit(n, k):
    """Returns whether k is a digit in n.

    >>> has_digit(10, 1)
    True
    >>> has_digit(12, 7)
    False
    """
    assert k >= 0 and k < 10
    while n > 0:
        last = n % 10
        n = n // 10
        if last == k:
            return True
    return False
print (unique_digits(1234123))