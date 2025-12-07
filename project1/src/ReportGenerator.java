import javax.swing.*;
import javax.swing.table.DefaultTableModel;
import javax.swing.table.DefaultTableCellRenderer;
import java.awt.*;
import java.io.*;
import java.text.DecimalFormat;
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
 *  * the benchmark result from a file
 *  * process the data and display the
 *  * result in a GUI table.
 *
 *@cmodified 7 Dec 2025
 *
 * @updated the file to use metal feel look
 * then align the columns shown
 * in project one document.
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
    }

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

        // Align the first column "Size" to the left
        table.getColumnModel().getColumn(0).setCellRenderer(new DefaultTableCellRenderer() {
            @Override
            public java.awt.Component getTableCellRendererComponent(JTable table, Object value, boolean isSelected,
                                                                    boolean hasFocus, int row, int column) {
                JLabel label = (JLabel) super.getTableCellRendererComponent(table, value, isSelected, hasFocus, row, column);
                label.setHorizontalAlignment(SwingConstants.LEFT);
                return label;
            }
        });

        // Create a DecimalFormat for Average Time to show 2 decimal places
        DecimalFormat avgTimeFormat = new DecimalFormat("#,##0.00");

        // Format and align all other columns to the right
        for (int i = 1; i < columnNames.length; i++) {
            table.getColumnModel().getColumn(i).setCellRenderer(new DefaultTableCellRenderer() {
                @Override
                public java.awt.Component getTableCellRendererComponent(JTable table, Object value, boolean isSelected,
                                                                        boolean hasFocus, int row, int column) {
                    JLabel label = (JLabel) super.getTableCellRendererComponent(table, value, isSelected, hasFocus, row, column);
                    label.setHorizontalAlignment(SwingConstants.RIGHT);

                    // Format Avg Time to show 2 decimal places
                    if (column == 3 && value instanceof Number) {
                        label.setText(avgTimeFormat.format(((Number) value).doubleValue()));                            // Format Avg Time
                    }
                    // Add percentage sign for Coef Count and Coef Time
                    else if (column == 2 && value instanceof Number) {
                        label.setText(String.format("%.2f%%", ((Number) value).doubleValue()));                         // Coef Count in percentage
                    } else if (column == 4 && value instanceof Number) {
                        label.setText(String.format("%.2f%%", ((Number) value).doubleValue()));                         // Coef Time in percentage
                    }

                    return label;
                }
            });
        }

        // Enable grid lines for rows and columns
        table.setShowGrid(true);
        table.setShowHorizontalLines(true);
        table.setShowVerticalLines(true);
        table.setGridColor(java.awt.Color.BLACK);

        // Create the frame and set the default title bar (with title aligned to the left by default)
        JFrame frame = new JFrame();
        frame.setTitle("Benchmark Report");                                                                             // Set the title of the window (aligned to the left by default)
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        frame.add(new JScrollPane(table), BorderLayout.CENTER);
        frame.setSize(600, 270);
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);

        // Set Metal Look and Feel
        try {
            UIManager.setLookAndFeel("javax.swing.plaf.metal.MetalLookAndFeel");
        } catch (ClassNotFoundException | InstantiationException | IllegalAccessException
                 | UnsupportedLookAndFeelException e) {
            e.printStackTrace();
        }
        // Apply the Metal look and feel updates
        SwingUtilities.updateComponentTreeUI(frame);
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

            // Format the output to match the desired structure
            resultList.add(new String[]{
                    String.valueOf(size),
                    String.format("%.2f", avgCount),                                                                    // Format Avg count as double
                    String.format("%.2f%%", coefCount),                                                                 // Add percentage sign to Coef Count
                    String.format("%.2f", avgTime),                                                                     // Format Avg Time as double
                    String.format("%.2f%%", coefTime)                                                                   // Add percentage sign to Coef Time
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
