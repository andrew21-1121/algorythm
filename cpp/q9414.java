import java.util.Scanner;
import java.util.Vector;
import java.util.Collections;
import java.lang.Math;

public class q9414 {
    
    private static int solve(Scanner sc) {
        int res = 0;
        Vector<Integer> v = new Vector<>();

        int curr;
        while (true) {
            curr = Integer.parseInt(sc.nextLine());
            if (curr == 0) {break;}
            v.add(curr);
        }

        Collections.sort(v);
        int n = v.size();
        for (int i=0; i<n; i++){
            res += Math.pow(v.elementAt(i), (n-i))*2;
        }
        return res;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int T;
        T = Integer.parseInt(sc.nextLine());

        for (int i=0; i<T; i++) {
            int res = solve(sc);
            if (res <= 5000000) {
                System.out.println(res);
            } else {
                System.out.println("Too expensive");
            }
        }
    }
}