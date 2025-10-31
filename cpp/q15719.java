import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.util.StringTokenizer;

public class q15719 {
    public static void main(String[] args) throws IOException {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in));
		BufferedWriter bw=new BufferedWriter(new OutputStreamWriter(System.out));
		StringTokenizer st;
        int n = Integer.parseInt(br.readLine());
        st = new StringTokenizer(br.readLine());
        
        long total = 0;
        for (int i=0; i<n; i++){
            total += Integer.parseInt(st.nextToken());
        }

        bw.write(((int)(total-(((long)n*(long)(n-1))/2)))+"");
        bw.flush();
    }
}