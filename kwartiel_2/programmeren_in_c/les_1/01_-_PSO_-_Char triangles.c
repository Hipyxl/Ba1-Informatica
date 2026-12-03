# include <stdio.h>

// Main program
int main(void) {
    int getal = 0;
    char character = '*';
    do {
        printf("Geef een getal tussen 1 en 8: ");
        scanf("%d", &getal);
    } while (getal < 1 || getal > 8);
    printf("Geef een character: ");
    scanf(" %c", &character);
    for (int i = 1; i <= getal; i++) {
        for (int w = 1; w <= getal; w++) {
            printf("%*s", getal-i, "");
            for (int j = 0; j < (2*i)-1; j++) {
                printf("%c", character);
            }
            printf("%*s", (getal-i)+1, "");
        }
        printf("\n");
    }
}