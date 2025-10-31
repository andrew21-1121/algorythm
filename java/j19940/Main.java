package j19940;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;

public class Main {
    static int min_click = 10000000;
    static int[] min_click_arr = new int[5];
    static int[] click_arr = {0, 0, 0, 0, 0};
    
    public static void dfs(int n, int click_cnt, int depth){
        // System.out.println(n+" "+click_cnt+" "+depth);
        // for (int i=0; i<5; i++) System.out.print(click_arr[i]+" ");
        // System.out.print("\n");
        if (depth == 2){
            if (min_click > click_cnt+Math.abs(n)){
                min_click = click_cnt+Math.abs(n);
                // System.out.println("갱신");
                for (int i=0; i<3; i++) Main.min_click_arr[i] = click_arr[i];
                if (n>=0) {
                    min_click_arr[3] = n; min_click_arr[4] = 0;
                } else { 
                    min_click_arr[3] = 0; min_click_arr[4] = -n;
                }
            }
            // System.out.print("|"+(click_cnt+Math.abs(n))+"| ");
            // for (int i=0; i<5; i++) System.out.print(min_click_arr[i]+" ");
            // System.out.print("\n");
        } else if (depth == 1) {
            if (n>=0) {
                // 딱 맞게
                click_arr[1] = n/10; click_arr[2] = 0;
                dfs(n%10, click_cnt+click_arr[1], depth+1);
                // 하나 더
                click_arr[1] = n/10+1; click_arr[2] = 0;
                dfs(n%10-10, click_cnt+click_arr[1], depth+1);
            } else {
                // 음수 나머지
                click_arr[1] = 0; click_arr[2] = (-n)/10;
                dfs(-((-n)%10), click_cnt+click_arr[2], depth+1);
                // 양수 나머지
                click_arr[1] = 0; click_arr[2] = (-n)/10+1;
                dfs(-((-n)%10-10), click_cnt+click_arr[2], depth+1);
            }
        } else { // depth == 0
            // 양수 나머지
            click_arr[0] = n/60;
            dfs(n%60, click_arr[0], depth+1);
            // 음수 나머지
            click_arr[0] = n/60+1;
            dfs(n%60-60, click_arr[0], depth+1);
        }

    }
    
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));

        int T = Integer.parseInt(br.readLine());


        for (int i=0; i<T; i++) {
            int n = Integer.parseInt(br.readLine());
            min_click = 10000000;
            dfs(n, 0, 0);
            for (int j=0; j<5; j++) bw.write(Main.min_click_arr[j]+" ");
            bw.write("\n");
        }
        bw.flush();
        bw.close();
    }
}