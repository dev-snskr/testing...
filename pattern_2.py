"""
          *
        ***
      *****
    *******
  *********
***********
"""
n = int(input("Enter no of lines: "))
odd = 1
for i in range(n-1, -1, -1):
    print(" "*(i-1), "*"*(odd))
    odd += 2
