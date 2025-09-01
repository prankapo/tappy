#include <stdio.h> /* line 6 in tests/test-c-06.md */

func1(); /* line 8 in tests/test-c-06.md */

int main() { /* line 10 in tests/test-c-06.md */
    fprintf(stdout, "Hello world!\n"); /* line 11 in tests/test-c-06.md */
    
    for (int i = 0; i < 10; ++i) { /* line 22 in tests/test-c-06.md */
        fprintf(stdout, "testing spaces to tabs conversion\n"); /* line 23 in tests/test-c-06.md */
    } /* line 24 in tests/test-c-06.md */
    
    int k = 0; /* line 30 in tests/test-c-06.md */
    for (int j = 10; j >= 0; j--) { /* line 31 in tests/test-c-06.md */
        fprintf(stdout, "testing testing...\n"); /* line 32 in tests/test-c-06.md */
        k += j +  (j << 4) + (k >> 1);;
    } /* line 34 in tests/test-c-06.md */
    return 0; /* line 14 in tests/test-c-06.md */
} /* line 15 in tests/test-c-06.md */
