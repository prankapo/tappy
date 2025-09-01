#include <stdio.h>

func1();

int main() {
    fprintf(stdout, "Hello world!\n");
    func1();
    return 0;
}
int func1() {
    return 64;
}
