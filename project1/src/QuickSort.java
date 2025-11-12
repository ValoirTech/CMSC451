/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This class will simulate
 * quicksort. It will repeatedly
 * partition an array into smaller
 * parts according to chosen pivot point
 * then recursively sort elements before
 * and after the partition.
 */
public class QuickSort extends AbstractSort {
    @Override
    public void sort(int[] array) throws UnsortedException {
        startSort();
        quickSort(array, 0, array.length - 1);
        endSort();

        if (!isSorted(array)) {
            throw new UnsortedException("QuickSort: Array not sorted correctly!");
        }
    }

    /*
     * The method below will
     * recursively divide an
     * array into smaller
     * subarrays, partitions
     * each subarray around
     * the pivot and sort them
     * until the entire array
     * is sorted.
     */
    private void quickSort(int[] array, int low, int high) {
        if (low < high) {
            int pi = partition(array, low, high);
            // Recursively sort elements before partition and after partition
            quickSort(array, low, pi - 1);
            quickSort(array, pi + 1, high);
        }
    } // end of quicksort

    /*
     * The method below will
     * partition array into
     * two subarrays that can
     * be sorted recursively
     */
    private int partition(int[] array, int low, int high) {
        int pivot = array[high];
        // Index of smaller element
        int i = low - 1;

        for (int j = low; j < high; j++) {
            incrementCount(); // critical operation (comparison)
            if (array[j] < pivot) {
                i++;
                // Swap array[i] and array[j]
                int temp = array[i];
                array[i] = array[j];
                array[j] = temp;
            }
        }

        // Swap the pivot element (array[high]) with the element at the correct pivot position (array[i+1])
        int temp = array[i + 1];
        array[i + 1] = array[high];
        array[high] = temp;

        // Return the final index of the pivot
        return i + 1;
    } // end of partition
} // end of quick sort class
