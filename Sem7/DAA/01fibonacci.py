#Write a program non-recursive and recursive program to calculate 
#Fibonacci numbers and analyze their time and space complexity.



def recursive_fibonacci(n):

    if n <= 1:
        return n
    else:
        return recursive_fibonacci(n-1) + recursive_fibonacci(n-2)


def non_recursive_fibonacci(n):

    first = 0
    second = 1

    print(first, end=" ")
    print(second, end=" ")

    while n-2 > 0:

        third = first + second

        first = second
        second = third

        print(third, end=" ")

        n -= 1


if __name__ == "__main__":

    n = 10

    print("Recursive Fibonacci:")
    for i in range(n):
        print(recursive_fibonacci(i), end=" ")

    print("\nNon-Recursive Fibonacci:")
    non_recursive_fibonacci(n)
