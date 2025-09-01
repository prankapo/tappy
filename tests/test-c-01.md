<!--lang: C;-->
Simple test file to check for the tangling of stem
Lorem ipsum iridani

```C
#include <stdio.h>

func1();

int main() {
    fprintf(stdout, "Hello world!\n");
    func1();
    return 0;
}
```

A quick brown fox jumped over a little lazy dog.

```C
int func1() {
    return 64;
}
```

```Makefile
.PHONY: run
run: a 
    ./a

a: a.c
    gcc -c a.c -o a.o
    gcc a.o -o a
```