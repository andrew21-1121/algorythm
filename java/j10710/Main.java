package j10710;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;

public class Main {
    public static void main(String[] args) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));

        int N, M;
        String[] str_arr;
        str_arr = br.readLine().split(" ");
        N = Integer.parseInt(str_arr[0]);
        M = Integer.parseInt(str_arr[1]);

        int[] roads = new int[N];
        for (int i=0; i<N; i++) roads[i] = Integer.parseInt(br.readLine());

        int[] weathers = new int[M];
        for (int j=0; j<M; j++) weathers[j] = Integer.parseInt(br.readLine());

        int[][] dp = new int[N][M];

        int total_min_ex = 1000000000;

        for (int k=0; k<M-N+1; k++) dp[0][k] = roads[0]*weathers[k];
        for (int i=1; i<N; i++) {
            int prev_min_ex = dp[i-1][i-1];
            for (int j=i; j<M-N+1+i; j++) {
                dp[i][j] = prev_min_ex + roads[i]*weathers[j];
                prev_min_ex = Math.min(prev_min_ex, dp[i-1][j]);
                if (i==N-1) total_min_ex = Math.min(total_min_ex, dp[i][j]);
            }
        }
        bw.write(total_min_ex+"");
        bw.flush();
        bw.close();
    }
}