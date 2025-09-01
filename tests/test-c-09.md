<!--lang: C; extension: c; tab-mode: f; tab-width: 4-->
<!--left-comment-str: /*; right-comment-str: */; backref: t-->
Program to check smart-indentation feature of Tappy
```C
/* <<Banner>>= */ "Program for testing smart-indentation feature of Tappy." 
```


We will be testing this by using switch case and control blocks.

```C
#include <stdio.h>

int main() {
    fprintf(stdout, "%s\n", /* <<Banner>> */);
    char c;
    fscanf(stdin, "%c", &c);
    switch(c) { /* <<Cases>> */ }
    for (int i = 0; i < (int) c; ++i) { /* <<Some statements which form the body of the for loop>> */ }
    return 0;
}
```

```C
/* <<Cases>>= */
case 'a': printf("You typed 'a'\n");
            break;
case 'b': printf("You typed 'b'\n");
            break;
default: printf("Whatever you typed, I don't know.\n");
```

```C
/* <<... body of the for loop>>= */
printf("%d", i);
printf("%c", c);
```