def fizzbuzz(n):
    i = 1 
    while i <= n:
        if i %3 == 0:
            print("Fizz")
        elif i %5 == 0:
            print("Buzz")
        elif i %3 == 0 and i %5 == 0:
            print("FizzBuzz")
        else:
            print(i)
        i += 1
result = fizzbuzz(16)
print(result)