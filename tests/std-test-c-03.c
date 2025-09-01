#include <stdio.h>

func1();

int main() {
    fprintf(stdout, "Hello world!\n");
    func1();	// Intentionally put spaces here
    return 0;
}
int func1() {
    for (int i = 0; i < 10; ++i) {
          fprintf(stdout, "testing spaces to tabs conversion\n");
    }
    return 64;
}
