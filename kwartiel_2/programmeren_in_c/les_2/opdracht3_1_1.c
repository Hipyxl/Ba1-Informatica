# include <stdio.h>
int main(void) {
    int nums[10];   /* uninitialized array */
    for (int i = 1; i <= 10; ++i)
    {
        nums[i] = i;
        printf("%i", nums[i]);
        printf("%i\n",i);
    }
}

