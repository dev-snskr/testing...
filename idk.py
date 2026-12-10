print("JAI SHREE RAM")
"""
     *
    ***
   *****
  *******
 *********
***********
"""

n = int(input("No of lines: "))
odd = 1
for i in range(0, n):
    print(" "*(n-i-1), end="")
    print("*"*(odd) if i!=0 else "*")
    odd+=2