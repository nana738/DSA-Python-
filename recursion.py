'''
What is Recursion?
A function calling itself.

🔹 Two Rules (VERY IMPORTANT)
1.Base Case → stops recursion
2.Recursive Case → function calls itself
'''

'''
program of factorial
def factorial(n):
    #Base case
    if n==0 or n==1:
        return 1
    
    #Recursive call
    return n*factorial(n-1)
print(factorial(5))
'''

'''
program of fibonacci
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))
'''