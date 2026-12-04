#include <stdio.h>
#define N 6
int main(void) {
    int nums[N] = {7, 3, 9, -2, 5, 0};
    int minimum = nums[0];
    for (int i = 0; i < N; i++) {
        if (minimum > nums[i]) {
            minimum = nums[i];
        }
    }
    printf("%d\n", minimum);
    return 0;
}