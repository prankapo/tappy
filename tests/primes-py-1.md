<!--lang: Python; extension: py; tab-mode: f; tab-width: 4-->
<!--left-comment-str: #; right-comment-str: #; backref: t-->
A program to print first 1000 prime numbers
===========================================

Here is a program to print 1000 prime numbers in Python, inspired by the similar program in Pascal presented by his
seminal paper on Literate Programming methodology. 

First, I am going to defined the printing functions here, unlike Knuth, who defined them later. This is because in
Python, a function's definition ought to be introduced before its call.

```Python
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
```

The structure of the program is given now. We will define constants and variables, post which we will introduce
statements for printing first m prime numbers in a neat manner. 
```Python
m = 1000
# <<Other constants of the program>> #
# <<Variables of   the program>> # 
# <<Print the first m prime numbers>> #
```

`<<Print the first m prime numbers>>`: We will first fill a table `p` with m prime numbers and then we will print it.
```Python
# <<Print the first m prime numbers>>= # 
# <<Fill table p with the first m prime numbers>> #
# <<Print table p>> #
```

Here is an important question: How should table `p` be represented? We want the contents of p to be printed nicely in
rows and columns on the terminal screen. But that does not mean that the structure of p should be complex. `p` will be
an array with a 1001 cells. Why 1001 cells and not 1000? Because the array used by Knuth had indexing starting from 1.
We are basically transpiling the program that he gave by hand to Python, so we will follow the etchings that he had
made.  
```Python
# <<Variables ... program>>= #
p = [0 for i in range(1001)]
```

Let us define the properties of a page. A page will have `rr` rows, `cc` columns and `ww` character position in each
column. That is, each entry in every column of every row can have at max 10 characters. 
```Python
# <<Other constants ...>>= # 
rr = 50     # Number of rows on each page
cc = 4      # Number of columns on each page
ww = 10     # Number of character positions in each column
```

Several variables are need to govern the output process. We specify them in `<<Variables ...>>`
* `page_number` is the number of the page being printed.
* `page_offset` is the index into `p` for the first entry on the current page. 
* `row_offset` is the index into `p` for the first entry in the current row. 
```Python
# <<Variables ...>>= # 
page_number = 1     # One more than the number of pages printed so far
page_offset = int() # Index into p for the first entry on the current page
row_offset = int()  # Index into p for the first entry in the current row
c = int()           # Runs through the columns in a row  
```

Now that the auxiliary variables have been introduced, the process of outputting table `p` almost writes itself.   

```Python
# <<Print table p>>= # 
page_number = 1
page_offset = 1
while page_offset <= m:
    # <<Output a page of answers>> # 
    page_number = page_number + 1
    page_offset = page_offset + rr * cc
```

A simple heading is printed at the top of each page. 
```Python
# <<Output a page      ...>>= # 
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
    # <<Output a line of answers>> # 
new_page()

```

And here is how we will print a line of answers...
```Python
# <<Output a line of answers>>= # 
for c in range(0, cc):
    if ((row_offset + c * rr) <= m):
        print_entry(p[row_offset + c * rr])
new_line()
```


Generating the primes
---------------------
The remaining task is to fill table `p` with the correct numbers. Let us do this
by generating its entries one at a time.   
```Python
# <<Fill table p...>>= # 
# <<Initialize the data structures>> # 
while k < m:
    j = j + 2
    j_prime = False
    # <<Increase j until it is the next prime number>> # 
    k = k + 1
    p[k] = j
```

We need to declare the two variables `k` and `j` that we just introduced.
```Python
# <<Variables of the program>>= # 
j = int()
k = int()
```

We can write the algorithm using the facts of number of theory.
```Python
# <<Increase j ...>>= # 
while not j_prime:
    # <<Update variables that depend on j>> # 
    # <<Give to j_prime the meaning: j is a prime number>> # 
    if not j_prime:
        j = j + 2
```

The loop runs till `j_prime` is not True, i.e., it is false. Introduce this
variables in `<<Variables ...>> #`.
```Python
# <<Variables ...>>= # 
j_prime = bool()
```


Now onto initializing `j`, `k`, and `p[1]`. 
```Python
# <<Initialize ...data structures>>= # 
j = 1
k = 1
p[1] = 2
```


_Copied verbatim from the paper_

Now we can apply more number theory in order to obtain further economies.  If  j
is not prime, its smallest prime factor pn will be √j or less.  Thus if we  know
a number ord such that
p[ord]2 >j,
and if j is odd, we need only test for divisors in the set {p[2],  .   .   .   ,
p[ord − 1]}. This is much faster than testing divisibility by {p[2], . . . , p[k]},
since ord tends to be much smaller than  k.   (Indeed,  when  k  is  large,  the
celebrated “prime number theorem” implies that famous demonstration  that  there
are  infinitely  many  prime  numbers  is  strong  enough  to  prove  only  that
pk+1 <= p1 . . . pk + 1. Advanced books on number theory come to our rescue by
showing that much more is true; for example, “Bertrand’s postulate” states  that
pk+1 < 2pk for all k.

```Python
# <<Variables ...>>= # 
ord = int()
square = int()
```


```Python
# <<Initialize the data structures>>= # 
ord = 2
square = 9
```

```Python
# <<Other constants ...>>= #  
ord_max = 30
```

```Python
# <<Update variables that depend on j>>= # 
if j == square:
    ord = ord + 1
    # <<Update variables that depend on ord>> # 
```

```Python
# <<Update variables ... ord>>= #  
square = p[ord] * p[ord] 
```




Inner Loop
----------
```Python
# <<Give to j_prime the meaning ...>>= # 
n = 2
j_prime = True
while ((n < ord) and j_prime):
    # <<If p[n] is a factor of j, set j_prime = False>> # 
    n = n + 1
```


```Python
# <<Variables ...>>= # 
n = int()       # Runs from 2 to ord when testing divisibility
```

```Python
# <<Variables ...>>= # 
mult = [0 for i in range(ord_max + 1)]   # runs through multiples of prime
```

When `ord` has been increased, we need to initialize a new element of the `mult`
array. 

```Python
# <<Update variables ... ord>>= # 
mult[ord - 1] = j
```

```Python
# <<If p[n] is a factor of j ...>>= # 
while mult[n] < j:
    mult[n] = mult[n] + p[n] + p[n]
if (mult[n] == j):
    j_prime = False
```

