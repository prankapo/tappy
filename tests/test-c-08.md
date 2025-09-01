<!--lang: C; extension: c; tab-mode: f; tab-width: 4-->
<!--left-comment-str: /*; right-comment-str: */; backref: t-->
Literate program for testing definition and reference names spread across more than 1 line.
This program also checks if pure references are expanded or not.
Lorem ipsum iridani

```C
#include <stdio.h>

func1();

int main() {
	fprintf(stdout, "Hello world!\n");
    /* <<   A very big line to mess with peoples head. The idea is to be nasty and try to break tappy. 
                    Let us see whether it holds up or not.>> */
    /* <<A very big line ...
                    Let us see whether it holds up or not.>>*/
	return 0;
}
```

A quick brown fox jumped over a little lazy dog.

```C
/*<<A very big line ...>>=*/
for (int i = 0; i < 10; ++i) {
    fprintf(stdout, "testing spaces to tabs conversion\n");
}
```

And we can add further to the definition of that nasty line.
```C
/* <<A very big line ... Let us see ...>>= */
while (1) {
    printf("Arghh! Stuck in the loop!");
    /* <<This is not required>> */
}
```