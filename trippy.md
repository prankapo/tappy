<!--lang: Python; extension: py; left-comment-str: #; backref: t-->

# `trippy`: A program to test a version of tappy

`trippy.py` or _Trippy_ is a Python program which tests a version of Tappy on a bunch of sample files `tests/` directory
and checks the tangled output for any inconsistencies with respect to standard results. These standard results are the
tangled out file produced by the very first version Tappy, v0.1, which I have found out to be satisfactorily tangled
from their literate programs.  

When a markdown file `a.md` is passed to tappy, if it has a valid configuration line, tappy will try its best to tangle
the code of out and write `a.ext` where `ext` is the extension as was interpreted by tappy from the config line(s).  
Names of literate program files in the `tests/` directory match the following pattern: `(.*)-(.*)-(\d*).md` where:
- First group matches the name the file, giving an idea of its purpose.
- Second group matches the extension of the file which will be tangled out from it.
- Third group is a number which differentiates it from other files having the the same first and second groups.  
There are 11 test literate programs, each testing a specific feature of tappy, whose name match the pattern
`test-c-\d\d.md`; tangling them using tappy should generate files having a name which should match `test-c-\d\d.c`. So,
`tappy test-c-09.md` should generate `test-c-09.c`. There are also 3 Python literate programs, `primes-py-[123].md`:
running the Python program which is tangled out from them should print the first 1000 prime numbers in a row-column
fashion. These three programs are a transpilation of the Pascal program which was presented by Knuth in his seminal
paper on literate programming.  

`trippy` performs a simple line-by-line comparison, results of which are printed out as percentage of match, which
determines whether a version of Tappy has passed or failed for that particular case.

The design of the program is simple: there are a bunch of files it reads, and compares the result with the standard
results.   

```Python
import os
import sys
import time
import re
import subprocess


# <<Collect literate program files in tests/ directory>>
# <<Tangle each literate program and compare the results>>
# <<Run the primes program and compare their output with the standard result>>
```


We will walk the directory and collect the names of all markdown files.  
```Python
# <<Collect literate program files in tests/ directory>>=
literate_program_files = []
for parent, subdir, files in os.walk('tests/'):
    for _file_ in files:
        if (os.path.splitext(_file_)[1] == '.md'):
            literate_program_files.append(os.path.join('tests', _file_))
```


Each literate program file needs to be tangled and its output compared. Tangling won't be done by installing the
current version of Tappy, but by copying the contents of the current version of `tappy/tappy4md.py` to
`tappy-current.py` and appending `\n\nmain()` to it.  
```Python
# <<Tangle each literate program ...>>=
# <<Form tappy-current.py>>
# We need to perform a bit of sorting of the files which will be tangled, such that the test programs which test 
# specific features of tappy are operated upon by tappy first and then the prime computing programs are tangled. 
literate_program_files.sort()
prime_computing_literate_program_files = literate_program_files[0:3]
literate_program_files = literate_program_files[3:] + prime_computing_literate_program_files
for lpf in literate_program_files:
    os.system(f'python3 tappy-current.py {lpf}')
    # <<Compare freshly tangled files with standard results>>
    # input()
```

```Python
# <<Form tappy-current.py>>=
os.system('cat tappy/tappy4md.py > tappy-current.py')
os.system('printf \'\\n\\nmain()\\n\' >> tappy-current.py')
```


How are we going to evaluate the output of tappy? We are going to compare the tangled-out file and the standard
tangled-out file line-by-line. For this, we need the names of the tangled out files, which we can get by figuring out
the extension from the name and forming the name of the tangled-out file. 
```Python
# <<Compare freshly tangled files with standard results>>=
l1 = os.path.splitext(lpf)[0].split('-')
# tuf = Tangled Up File
tuf = '-'.join(l1) + '.' + l1[1]
l2 = lpf.split(os.sep)
# std_tuf = STanDard Tangled Up File
std_tuf = os.sep.join(l2[0:-1]) + os.sep + 'std-' + os.path.splitext(l2[-1])[0] + '.' + l1[1]
with open(tuf, 'r') as fp:
    tangled_up_lines = fp.readlines()
with open(std_tuf, 'r') as fp:
    std_tangled_up_lines = fp.readlines()
```


Then, we start the comparison by counting the number of lines in the current result and the standard one. If there is a
mismatch, we end further comparison with a note mentioning the difference. If they match, we compare the lines till they
don't match. $\text{Score} = \frac{\text{Number of lines which match}}{\text{Total number of lines}} * 100\%$
```Python
# <<Compare ...>>=
if (len(tangled_up_lines) != len(std_tangled_up_lines)):
    print(f"** FAILED for \'{tuf}\': Mismatch in number of lines in \'{tuf}\' and \'{std_tuf}\' **")
    continue
score = 0
culprit_lno = 0
for i in range(len(tangled_up_lines)):
    if (tangled_up_lines[i] == std_tangled_up_lines[i]):
        score += 1
    else:
        culprit_lno = i + 1
        break
score = score * 100 / len(tangled_up_lines)
if (int(round(score, 0)) == 100):
    print(f"PASSED for \'{lpf}\': \'{lpf}\' tangled to \'{tuf}\' and compared with \'{std_tuf}\'.")
else:
    print(f"FAILED for \'{lpf}\' with a score {score}%: \'{lpf}\' tangled to \'{tuf}\' and compared with \'{std_tuf}\'.", 
            f"Mismatch starts from lno {culprit_lno}: {tangled_up_lines[culprit_lno]}")
```

The final comparison which trippy performs is that between the list of first 1000 primes numbers that have been
generated by Python scripts tangled out of `primes-py-1.md`, `primes-py-2.md` and `primes-py-3.md`, and the standard
list of 1000 prime numbers, in row-column format, saved as `std-first-1000-primes.txt`. We will run each script one by
one, redirect its output to `first-1000-primes.txt`, and then perform the comparison.  
```Python
# <<Run the primes program ...>>= 
print("\nEvaluation of Python scripts for printing the first 1000 prime numbers")
print("-" * 70)
with open('tests/std-first-1000-primes.txt', 'r') as fp:
    std_first_1000_primes = fp.readlines()
for script in ['tests/primes-py-1.py', 'tests/primes-py-2.py', 'tests/primes-py-3.py']:
    cmd = f'python3 {script} > tests/first-1000-primes.txt'
    os.system(cmd)
    result = 'PASSED'
    with open('tests/first-1000-primes.txt', 'r') as fp:
        first_1000_primes = fp.readlines()
    if (len(first_1000_primes) != len(std_first_1000_primes)):
        print(f"FAILED for {script}: Incorrect number of lines in the output of {script}")
    for i in range(len(first_1000_primes)):
        if (first_1000_primes[i] != std_first_1000_primes[i]):
            result = 'FAILED'
            print(f"FAILED for {script}: Output of {script} has lno {i + 1} as {first_1000_primes[i]}", 
                    f"but it should be {std_first_1000_primes[i]}")
            break
    if (result == 'PASSED'):
        print(f"PASSED for \'{script}\'")
```