<!--lang: C; extension: c; tab-mode: f; tab-width: 4; left-comment-str: /*; right-comment-str: */-->
Literate program for testing basic expansion of references.
Lorem ipsum iridani

```C
#include <stdio.h>

func1();

int main() {
	fprintf(stdout, "Hello world!\n");
    /* <<for loop>> */
	return 0;
}
```

A quick brown fox jumped over a little lazy dog.

```C
/* <<for loop>>= */
for (int i = 0; i < 10; ++i) {
    fprintf(stdout, "testing spaces to tabs conversion\n");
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