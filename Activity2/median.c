#include <stdio.h>

void sort(int numbers[], int n)
{
    int i, j, key;

    for (i = 1; i < n; i++)
    {
        key = numbers[i];
        j = i - 1;

        // Shift elements that are greater than key to the right
        while (j >= 0 && numbers[j] > key)
        {
            numbers[j + 1] = numbers[j];
            j--;
        }

        // Place key in the correct position
        numbers[j + 1] = key;
    }
}

// Sort the elements and find median
float sortAndFindMedian(int numbers[], int n)
{
    sort(numbers, n);

    if (n % 2 == 0)
    {
        return (numbers[n / 2 - 1] + numbers[n / 2]) / 2.0;
    }
    else
    {
        return numbers[n / 2];
    }
}

// Print array
void printArray(int arr[], int n)
{
    for (int i = 0; i < n; i++)
    {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main()
{
    // Test case 1
    int test1[] = {5, 2, 8, 1, 9};
    int n1 = 5;
    printf("Original Array1: ");
    printArray(test1, n1);
    float median1 = sortAndFindMedian(test1, n1);
    printf("Sorted Array1: ");
    printArray(test1, n1);
    printf("Median1: %.2f\n", median1);

    // Test case 2
    int test2[] = {4, 2, 7, 1};
    int n2 = 4;
    printf("Original Array2: ");
    printArray(test2, n2);
    float median2 = sortAndFindMedian(test2, n2);
    printf("Sorted Array2: ");
    printArray(test2, n2);
    printf("Median2: %.2f\n", median2);

    // Test case 3
    int test3[] = {42};
    int n3 = 1;
    printf("Original Array3: ");
    printArray(test3, n3);
    float median3 = sortAndFindMedian(test3, n3);
    printf("Sorted Array3: ");
    printArray(test3, n3);
    printf("Median3: %.2f\n", median3);
}