/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This class will
 * simulate the bubble sort
 * algorithm. It will iterate
 * through the elements of
 * an array, check if current
 * element at index j is greater
 * than the next element j + 1.
 * If true, then the items will be
 * swapped and the next item will be
 * checked.
 */

public class BubbleSort extends AbstractSort {
    @Override
    public void sort(int[] array) throws UnsortedException {
        startSort();

        int n = array.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - i - 1; j++) {
                incrementCount(); // critical operation (comparison)
                if (array[j] > array[j + 1]) {
                    int temp = array[j];
                    array[j] = array[j + 1];
                    array[j + 1] = temp;
                }
            }
        }
        endSort();

        if (!isSorted(array)) {
            throw new UnsortedException("BubbleSort: Array not sorted correctly!");
        }
    }
} // end of bubble sort
