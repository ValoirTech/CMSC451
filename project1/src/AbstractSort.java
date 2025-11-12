/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This class will serve as
 * the blueprint for implementing
 * various sorting algorithms.
 * It provides the necessary methods
 * for starting and stopping a timer,
 * counting operations and verifying
 * the sorted result.
 */

public abstract class AbstractSort {
    private long startTime;
    private long endTime;
    private int count;

    public abstract void sort(int[] array) throws UnsortedException;

    /*
     * The method below will record
     * the system current time and store it
     * as the start time of an operation.
     */
    protected void startSort() {
        count = 0;
        startTime = System.nanoTime();
    }

    /*
     * The method below will record
     * the system current time and store it
     * as the end of an operation.
     */
    protected void endSort() {
        endTime = System.nanoTime();
    }

    /*
     * The method below will increment
     * the number of operations by 1.
     */
    protected void incrementCount() {
        count++;
    }

    /*
     * The method below will return
     * the final count of operation
     * recorded during the sort.
     */
    public int getCount() {
        return count;
    }

    /*
     * The method below will
     * calculate and return the
     * total time elapsed in nanoseconds.
     */
    public long getTime() {
        return endTime - startTime;
    }

    /*
     * The method below will iterate
     * through an array and check if
     * the array is sorted in ascending order
     * and returns true if it is and false
     * if it is not.
     */
    protected boolean isSorted(int[] array) {
        for (int i = 1; i < array.length; i++) {
            if (array[i - 1] > array[i]) {
                return false;
            }
        }
        return true;
    }
} // end of class
