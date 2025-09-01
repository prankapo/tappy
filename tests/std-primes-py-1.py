def print_string(s): # line 13 in tests/primes-py-1.md #
    print(s, end = '') # line 14 in tests/primes-py-1.md #

def print_integer(s): # line 16 in tests/primes-py-1.md #
    print(f'{s:>1}', end = '') # line 17 in tests/primes-py-1.md #

def print_entry(s): # line 19 in tests/primes-py-1.md #
    print(f'{s:>10}', end = '') # line 20 in tests/primes-py-1.md #

def new_line(): # line 22 in tests/primes-py-1.md #
    print() # line 23 in tests/primes-py-1.md #

def new_page(): # line 25 in tests/primes-py-1.md #
    print('-' * 80, end = '\n\n') # line 26 in tests/primes-py-1.md #
m = 1000 # line 32 in tests/primes-py-1.md #
 
rr = 50     # Number of rows on each page # line 59 in tests/primes-py-1.md #
cc = 4      # Number of columns on each page # line 60 in tests/primes-py-1.md #
ww = 10     # Number of character positions in each column # line 61 in tests/primes-py-1.md #
  
ord_max = 30 # line 195 in tests/primes-py-1.md #

p = [0 for i in range(1001)] # line 52 in tests/primes-py-1.md #
 
page_number = 1     # One more than the number of pages printed so far # line 70 in tests/primes-py-1.md #
page_offset = int() # Index into p for the first entry on the current page # line 71 in tests/primes-py-1.md #
row_offset = int()  # Index into p for the first entry in the current row # line 72 in tests/primes-py-1.md #
c = int()           # Runs through the columns in a row   # line 73 in tests/primes-py-1.md #
 
j = int() # line 134 in tests/primes-py-1.md #
k = int() # line 135 in tests/primes-py-1.md #
 
j_prime = bool() # line 152 in tests/primes-py-1.md #
 
ord = int() # line 182 in tests/primes-py-1.md #
square = int() # line 183 in tests/primes-py-1.md #
 
n = int()       # Runs from 2 to ord when testing divisibility # line 227 in tests/primes-py-1.md #
 
mult = [0 for i in range(ord_max + 1)]   # runs through multiples of prime # line 232 in tests/primes-py-1.md # 
 
 
 
j = 1 # line 159 in tests/primes-py-1.md #
k = 1 # line 160 in tests/primes-py-1.md #
p[1] = 2 # line 161 in tests/primes-py-1.md #
 
ord = 2 # line 189 in tests/primes-py-1.md #
square = 9 # line 190 in tests/primes-py-1.md # 
while k < m: # line 123 in tests/primes-py-1.md #
    j = j + 2 # line 124 in tests/primes-py-1.md #
    j_prime = False # line 125 in tests/primes-py-1.md #
     
    while not j_prime: # line 141 in tests/primes-py-1.md #
         
        if j == square: # line 200 in tests/primes-py-1.md #
            ord = ord + 1 # line 201 in tests/primes-py-1.md #
              
            square = p[ord] * p[ord]  # line 207 in tests/primes-py-1.md #
             
            mult[ord - 1] = j # line 240 in tests/primes-py-1.md #  
         
        n = 2 # line 217 in tests/primes-py-1.md #
        j_prime = True # line 218 in tests/primes-py-1.md #
        while ((n < ord) and j_prime): # line 219 in tests/primes-py-1.md #
             
            while mult[n] < j: # line 245 in tests/primes-py-1.md #
                mult[n] = mult[n] + p[n] + p[n] # line 246 in tests/primes-py-1.md #
            if (mult[n] == j): # line 247 in tests/primes-py-1.md #
                j_prime = False # line 248 in tests/primes-py-1.md # 
            n = n + 1 # line 221 in tests/primes-py-1.md # 
        if not j_prime: # line 144 in tests/primes-py-1.md #
            j = j + 2 # line 145 in tests/primes-py-1.md # 
    k = k + 1 # line 127 in tests/primes-py-1.md #
    p[k] = j # line 128 in tests/primes-py-1.md #
 
page_number = 1 # line 80 in tests/primes-py-1.md #
page_offset = 1 # line 81 in tests/primes-py-1.md #
while page_offset <= m: # line 82 in tests/primes-py-1.md #
     
    print_string('The First ') # line 91 in tests/primes-py-1.md #
    print_integer(m) # line 92 in tests/primes-py-1.md #
    print_string(' Prime Numbers --- Page ') # line 93 in tests/primes-py-1.md #
    print_integer(page_number) # line 94 in tests/primes-py-1.md #
    new_line() # line 95 in tests/primes-py-1.md #
    new_line() # line 96 in tests/primes-py-1.md #
    for row in range(rr): # line 97 in tests/primes-py-1.md #
        row_offset = page_offset + row # line 98 in tests/primes-py-1.md #
        if row_offset > m: # line 99 in tests/primes-py-1.md #
            break # line 100 in tests/primes-py-1.md #
         
        for c in range(0, cc): # line 109 in tests/primes-py-1.md #
            if ((row_offset + c * rr) <= m): # line 110 in tests/primes-py-1.md #
                print_entry(p[row_offset + c * rr]) # line 111 in tests/primes-py-1.md #
        new_line() # line 112 in tests/primes-py-1.md # 
    new_page() # line 102 in tests/primes-py-1.md #
     
    page_number = page_number + 1 # line 84 in tests/primes-py-1.md #
    page_offset = page_offset + rr * cc # line 85 in tests/primes-py-1.md #
