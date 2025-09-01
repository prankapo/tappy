#include <stdio.h>

func1();

int main() {
    fprintf(stdout, "Hello world!\n");
    
    for (int i = 0; i < 10; ++i) {
        fprintf(stdout, "testing spaces to tabs conversion\n");
    }
    
    int k = 0;
    for (int j = 10; j >= 0; j--) {
        fprintf(stdout, "testing testing...\n");
        k += j + (j << 4) + (k >> 1);;
    }
    return 0;
}
