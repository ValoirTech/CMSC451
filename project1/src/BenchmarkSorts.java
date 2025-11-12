import java.io.FileWriter;
import java.io.IOException;
import java.util.Random;

/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This program will compare
 * the Bubblesort and Quicksort based
 * on execution time and the number
 * of operations over different
 * array sizes. It will run each sort
 * 40 times then save the result to
 * separate files.
 */

public class BenchmarkSorts {

    public static void main(String[] args) {
        AbstractSort sort1 = new BubbleSort();
        AbstractSort sort2 = new QuickSort();

        int[] sizes = {100, 200, 300, 400, 500, 1000, 2000, 4000, 6000, 8000, 10000, 20000};
        int runs = 40;

        try (FileWriter file1 = new FileWriter("BubbleSortResults.txt");
             FileWriter file2 = new FileWriter("QuickSortResults.txt")) {

            // JVM warm-up phase
            System.out.println("Warming up JVM...");
            warmUp(sort1, sort2);

            System.out.println("Starting benchmark...");
            Random rand = new Random();

            for (int size : sizes) {
                file1.write(size + " ");
                file2.write(size + " ");

                for (int i = 0; i < runs; i++) {
                    int[] baseData = generateData(size, rand);

                    int[] data1 = baseData.clone();
                    int[] data2 = baseData.clone();

                    // Bubble Sort
                    sort1.sort(data1);
                    file1.write(sort1.getCount() + " " + sort1.getTime() + " ");

                    // Quick Sort
                    sort2.sort(data2);
                    file2.write(sort2.getCount() + " " + sort2.getTime() + " ");
                }

                file1.write("\n");
                file2.write("\n");
                System.out.println("Completed n = " + size);
            }

            System.out.println("Benchmark completed. Results saved to files.");

        } catch (IOException | UnsortedException e) {
            e.printStackTrace();
        }
    }

    /*
     * The method below will
     * generate an array filled
     * with random integers then
     * return the array
     * of random integers.
     */
    private static int[] generateData(int size, Random rand) {
        int[] data = new int[size];
        for (int i = 0; i < size; i++) {
            data[i] = rand.nextInt(1000000);
        }
        return data;
    }

    /*
     * The method below will
     * execute the sorting algorithm
     * multiple times on random data
     * to ensure the JVM has had a
     * chance to optimize the
     * sorting logic.
     */
    private static void warmUp(AbstractSort sort1, AbstractSort sort2) {
        Random rand = new Random();
        int[] data = generateData(1000, rand);
        try {
            for (int i = 0; i < 10; i++) {
                sort1.sort(data.clone());
                sort2.sort(data.clone());
            }
        } catch (UnsortedException e) {
            e.printStackTrace();
        }
    }
} // end of benchmark sorts
