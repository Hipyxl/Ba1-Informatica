#include <stdio.h>
#define SIZE 10
void size(int nums[SIZE])
{
    printf("int array size: %zd\n", sizeof(nums));
}

int main()
{
    double doubles[SIZE] = {.0, .1, .2, .3, .4, .5, .6, .7, .8, .9};
    int ints[SIZE] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
    printf("double array: %zd\n", sizeof(doubles));
    printf("int array main: %zd\n", sizeof(ints));
    size(ints);
    return 0;
}