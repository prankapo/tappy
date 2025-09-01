<!--lang: C; extension: c; tab-mode: f; tab-width: 4-->
Literate program for testing the ability to convert tabs to spaces
Lorem ipsum iridani

```C
#include <stdio.h>

func1();

int main() {
	fprintf(stdout, "Hello world!\n");
    func1();	// Intentionally put spaces here
	return 0;
}
```

A quick brown fox jumped over a little lazy dog.

```C
int func1() {
	for (int i = 0; i < 10; ++i) {
		  fprintf(stdout, "testing spaces to tabs conversion\n");
	}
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