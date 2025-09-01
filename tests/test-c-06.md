<!--lang: C; extension: c; tab-mode: f; tab-width: 4; left-comment-str: /*; right-comment-str: */; backref: t-->
Literate program for testing completion of partial references, and definitions split across blocks
Lorem ipsum iridani

```C
#include <stdio.h>

func1();

int main() {
	fprintf(stdout, "Hello world!\n");
    /* <<for ...>> */
    /* <<Another for loop to mess with you>> */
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

Now I will define `<<Another for loop to mess with you>>`.
```C
/* <<Another ... you>>= */
int k = 0;
for (int j = 10; j >= 0; j--) {
    fprintf(stdout, "testing testing...\n");
    k += j + /* <<A complex expression>> */;
}
```

But what is the complex expression? Let me tell you!

```C
/* << ... complex ...>>=*/ (j << 4) + (k >> 1);
```