
public class MatrixMultiplication {

    static int N = 3;

    // Normal Matrix Multiplication
    static void normalMultiply(int[][] A, int[][] B, int[][] C) {

        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                C[i][j] = 0;

                for (int k = 0; k < N; k++) {
                    C[i][j] += A[i][k] * B[k][j];
                }
            }
        }
    }

    // Multithreaded Matrix Multiplication
    static void threadedMultiply(int[][] A, int[][] B, int[][] C) {

        Thread[] threads = new Thread[N];

        for (int i = 0; i < N; i++) {

            final int row = i;

            threads[i] = new Thread(() -> {

                for (int j = 0; j < N; j++) {
                    C[row][j] = 0;

                    for (int k = 0; k < N; k++) {
                        C[row][j] += A[row][k] * B[k][j];
                    }
                }

            });

            threads[i].start();
        }

        // Wait for all threads to finish
        for (int i = 0; i < N; i++) {
            try {
                threads[i].join();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }
        }
    }

    // Display Matrix
    static void display(int[][] C) {
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                System.out.print(C[i][j] + " ");
            }
            System.out.println();
        }
    }

    public static void main(String[] args) {

        int[][] A = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };

        int[][] B = {
            {9, 8, 7},
            {6, 5, 4},
            {3, 2, 1}
        };

        int[][] C1 = new int[N][N];
        int[][] C2 = new int[N][N];

        // Normal Multiplication
        long start = System.nanoTime();
        normalMultiply(A, B, C1);
        long end = System.nanoTime();

        long normalTime = end - start;

        // Multithreaded Multiplication
        start = System.nanoTime();
        threadedMultiply(A, B, C2);
        end = System.nanoTime();

        long threadedTime = end - start;

        System.out.println("Normal Matrix Multiplication:");
        display(C1);

        System.out.println("\nMultithreaded Matrix Multiplication:");
        display(C2);

        System.out.println("\nNormal Execution Time: "
                           + normalTime + " ns");

        System.out.println("Multithreaded Execution Time: "
                           + threadedTime + " ns");

        System.out.println("\nBoth Results Same: "
                           + java.util.Arrays.deepEquals(C1, C2));
    }
}
