import java.util.Scanner;
import java.lang.Math;
import java.math.BigInteger;
import java.util.Collections;
import java.util.Arrays;

public class q1758 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int N = Integer.parseInt(sc.nextLine());
    
        Integer[] arr = new Integer[N];

        for (int i=0; i<N; i++){
            arr[i] = Integer.parseInt(sc.nextLine());
        }

        BigInteger total = new BigInteger("0");
        Arrays.sort(arr, Collections.reverseOrder());
        for (int i=0; i<N; i++){
            total = total.add(new BigInteger(Math.max(arr[i]-i, 0)+""));
        }
        System.out.println(total.toString());
    }
}
