package j1620;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.IOException;
import java.lang.NumberFormatException;
import java.util.HashMap;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));

        String[] splited = br.readLine().split(" ");
        int N = Integer.parseInt(splited[0]);
        int M = Integer.parseInt(splited[1]);

        HashMap<String, String> str_int_map = new HashMap<String, String>();
        String[] int_str_map = new String[N+1];

        for (int i=1; i<N+1; i++){
            String str = br.readLine();
            str_int_map.put(str, i+"");
            int_str_map[i] = str;
        }

        for (int i=0; i<M; i++){
            String str = br.readLine();
            try {
                int k = Integer.parseInt(str);
                bw.write(int_str_map[k]+"\n");
            } catch (NumberFormatException e){
                bw.write(str_int_map.get(str)+"\n");
            }
        }
        bw.flush();
        bw.close();
    }
}