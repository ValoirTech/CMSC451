/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This program will be used
 * to signal an error when something
 * that is supposed to be sorted, but it isn't.
 */

public class UnsortedException extends Exception {
    public UnsortedException(String message) {
        super(message);
    }
} // end of exception class
