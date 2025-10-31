package j28038;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] str_arr;

        int T = Integer.parseInt(sc.nextLine());

        double x, y, r, theta;
        for (int i=0; i<T; i++) {
            if (Integer.parseInt(sc.nextLine()) == 1) {
                str_arr = sc.nextLine().split(" ");
                x = Double.parseDouble(str_arr[0]); y = Double.parseDouble(str_arr[1]);
                r = Math.sqrt(x*x+y*y);
                theta = Math.atan2(y, x);
                if (theta < 0) theta += Math.PI*2;
                System.out.println(r+" "+theta);
                // if (x == 0 && y == 0) theta = 0.0;
                // else if (x == 0 && y != 0) theta = Math.PI/2;
                // else theta = Math.atan(y/x);
                // if ((y<0) || (y == 0 && x < 0)) theta += Math.PI;
                // System.out.println(r+" "+theta);
            } else {
                str_arr = sc.nextLine().split(" ");
                r = Double.parseDouble(str_arr[0]); theta = Double.parseDouble(str_arr[1]);
                System.out.println(r*Math.cos(theta)+" "+r*Math.sin(theta));
            }
        }
    }
}