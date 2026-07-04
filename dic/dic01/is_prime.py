def is_prime (n):
    assert n >=1 and type(n)==int , 'n must be an integer greater than 1'
    if n == 1:
        return False
    k = 2 
    while k < n :
        if n % k ==0:
            return False
        k += 1
    return True
print(is_prime(9))