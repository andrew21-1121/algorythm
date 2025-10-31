package j31834;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int T = Integer.parseInt(sc.nextLine());
        for (int i=0; i<T; i++){
            String str = sc.nextLine();
            String[] in_arr = str.split(" ");
            int n = Integer.parseInt(in_arr[0]);
            int s = Integer.parseInt(in_arr[1]);
            int e = Integer.parseInt(in_arr[2]);

            if (s>e) {
                s = n-s+1;
                e = n-e+1;
            }

            int res = 0;
            if (e-s==1){
                if (s==1 && e==n) res = 0;
                else res = 1;
            } else {
                if (s==1 && e==n) res = 0;
                else if (s==1 && e!=n) res = 1;
                else res = 2;
            }

            System.out.println(res);
        }
    }
}