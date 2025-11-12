import javax.swing.*;
import javax.swing.table.DefaultTableModel;
import java.io.*;
import java.util.ArrayList;
import java.util.List;

/**
 * Final Project
 *
 * @author Telfort, Pierre
 *
 * @created 8 Nov 2025
 *
 * @summary This program will read
 * the benchmark result from a file
 * process the data and display the
 * result in a GUI table.
 */

public class ReportGenerator {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            try {
                new ReportGenerator().createAndShowGUI();
            } catch (IOException e) {
                e.printStackTrace();
            }
        });
    } // end of main

    private void createAndShowGUI() throws IOException {
        // Choose file with JFileChooser
        JFileChooser chooser = new JFileChooser(".");
        chooser.setDialogTitle("Select Benchmark Result File");
        int result = chooser.showOpenDialog(null);
        if (result != JFileChooser.APPROVE_OPTION) {
            System.out.println("No file selected. Exiting.");
            return;
        }

        File selectedFile = chooser.getSelectedFile();
        List<String[]> reportData = processFile(selectedFile);

        // Create Table Model
        String[] columnNames = {"Size", "Avg Count", "Coef Count", "Avg Time", "Coef Time"};
        DefaultTableModel model = new DefaultTableModel(columnNames, 0);

        for (String[] row : reportData) {
            model.addRow(row);
        }

        JTable table = new JTable(model);
        JScrollPane scrollPane = new JScrollPane(table);

        JFrame frame = new JFrame("Benchmark Report");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.add(scrollPane);
        frame.setSize(600, 400);
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }

    /*
     * The method below will
     * read the file containing
     * the benchmark data then
     * process each line of data
     * and compute the metrics
     * such as average,
     * the coefficient of variation
     * from the extracted data then
     * display the result.
     */
    private List<String[]> processFile(File file) throws IOException {
        List<String[]> resultList = new ArrayList<>();
        BufferedReader reader = new BufferedReader(new FileReader(file));
        String line;

        while ((line = reader.readLine()) != null) {
            String[] values = line.trim().split("\\s+");
            if (values.length < 3) continue;

            int size = Integer.parseInt(values[0]);
            List<Integer> counts = new ArrayList<>();
            List<Long> times = new ArrayList<>();

            // Extract 40 pairs of (count, time)
            for (int i = 1; i < values.length; i += 2) {
                if (i + 1 < values.length) {
                    counts.add(Integer.parseInt(values[i]));
                    times.add(Long.parseLong(values[i + 1]));
                }
            }

            // Compute averages and coefficients of variation
            double avgCount = average(counts);
            double coefCount = coefficientOfVariation(counts, avgCount);
            double avgTime = average(times);
            double coefTime = coefficientOfVariation(times, avgTime);

            resultList.add(new String[]{
                    String.valueOf(size),
                    String.format("%.2f", avgCount),
                    String.format("%.2f%%", coefCount),
                    String.format("%.2f", avgTime),
                    String.format("%.2f%%", coefTime)
            });
        }

        reader.close();
        return resultList;
    } // end of process file method

    /*
     * The method below will
     * calculate the mean of
     * a given list.
     */
    private double average(List<? extends Number> list) {
        double sum = 0;
        for (Number n : list) {
            sum += n.doubleValue();
        }
        return sum / list.size();
    } // end of average method

    /*
     * The method below will
     * calculate the
     * coefficient of variation;
     * a normalized measure of
     * the dispersion of the
     * dataset relatively to its means.
     */
    private double coefficientOfVariation(List<? extends Number> list, double mean) {
        double sumSq = 0;
        for (Number n : list) {
            double diff = n.doubleValue() - mean;
            sumSq += diff * diff;
        }
        double stddev = Math.sqrt(sumSq / list.size());
        return (stddev / mean) * 100;
    }
} // end of report class
