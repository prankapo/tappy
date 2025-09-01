#include <stdio.h> /* line 12 in tests/test-c-09.md */

int main() { /* line 14 in tests/test-c-09.md */
    fprintf(stdout, "%s\n",  "Program for testing smart-indentation feature of Tappy." );
    char c; /* line 16 in tests/test-c-09.md */
    fscanf(stdin, "%c", &c); /* line 17 in tests/test-c-09.md */
    switch(c) { 
                case 'a': printf("You typed 'a'\n"); /* line 26 in tests/test-c-09.md */
                            break; /* line 27 in tests/test-c-09.md */
                case 'b': printf("You typed 'b'\n"); /* line 28 in tests/test-c-09.md */
                            break; /* line 29 in tests/test-c-09.md */
                default: printf("Whatever you typed, I don't know.\n"); /* line 30 in tests/test-c-09.md */ }
    for (int i = 0; i < (int) c; ++i) { 
                                        printf("%d", i); /* line 35 in tests/test-c-09.md */
                                        printf("%c", c); /* line 36 in tests/test-c-09.md */ }
    return 0; /* line 20 in tests/test-c-09.md */
} /* line 21 in tests/test-c-09.md */
