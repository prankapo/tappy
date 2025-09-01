#include <stdio.h> /* line 7 in tests/test-c-07.md */

func1(); /* line 9 in tests/test-c-07.md */

int main() { /* line 11 in tests/test-c-07.md */
    fprintf(stdout, "Hello world!\n"); /* line 12 in tests/test-c-07.md */
    
    for (int i = 0; i < 10; ++i) { /* line 23 in tests/test-c-07.md */
        fprintf(stdout, "testing spaces to tabs conversion\n"); /* line 24 in tests/test-c-07.md */
    } /* line 25 in tests/test-c-07.md */
    
    int k = 0; /* line 31 in tests/test-c-07.md */
    for (int j = 10; j >= 0; j--) { /* line 32 in tests/test-c-07.md */
        fprintf(stdout, "testing testing...\n"); /* line 33 in tests/test-c-07.md */
        k += j +  (j << 4) + (k >> 1);;
    } /* line 35 in tests/test-c-07.md */
    return 0; /* line 15 in tests/test-c-07.md */
} /* line 16 in tests/test-c-07.md */
