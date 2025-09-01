def print_string(s):
    print(s, end = '')

def print_integer(s):
    print(f'{s:>1}', end = '')

def print_entry(s):
    print(f'{s:>10}', end = '')

def new_line():
    print()

def new_page():
    print('-' * 80, end = '\n\n')
m = 1000

rr = 50     # Number of rows on each page
cc = 4      # Number of columns on each page
ww = 10     # Number of character positions in each column

ord_max = 30

p = [0 for i in range(1001)]

page_number = 1     # One more than the number of pages printed so far
page_offset = int() # Index into p for the first entry on the current page
row_offset = int()  # Index into p for the first entry in the current row
c = int()           # Runs through the columns in a row  

j = int()
k = int()

j_prime = bool()

ord = int()
square = int()

n = int()       # Runs from 2 to ord when testing divisibility

mult = [0 for i in range(ord_max + 1)]   # runs through multiples of prime



j = 1
k = 1
p[1] = 2

ord = 2
square = 9
while k < m:
    j = j + 2
    j_prime = False
    
    while not j_prime:
        
        if j == square:
            ord = ord + 1
            
            square = p[ord] * p[ord] 
            
            mult[ord - 1] = j
        
        n = 2
        j_prime = True
        while ((n < ord) and j_prime):
            
            while mult[n] < j:
                mult[n] = mult[n] + p[n] + p[n]
            if (mult[n] == j):
                j_prime = False
            n = n + 1
        if not j_prime:
            j = j + 2
    k = k + 1
    p[k] = j

page_number = 1
page_offset = 1
while page_offset <= m:
    
    print_string('The First ')
    print_integer(m)
    print_string(' Prime Numbers --- Page ')
    print_integer(page_number)
    new_line()
    new_line()
    for row in range(rr):
        row_offset = page_offset + row
        if row_offset > m:
            break
        
        for c in range(0, cc):
            if ((row_offset + c * rr) <= m):
                print_entry(p[row_offset + c * rr])
        new_line()
    new_page()
    
    page_number = page_number + 1
    page_offset = page_offset + rr * cc
