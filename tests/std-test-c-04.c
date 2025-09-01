#include <stdio.h>

func1();

int main() {
    fprintf(stdout, "Hello world!\n");
    
    for (int i = 0; i < 10; ++i) {
        fprintf(stdout, "testing spaces to tabs conversion\n");
    }
    return 0;
}
