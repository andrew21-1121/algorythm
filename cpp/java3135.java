import java.util.Scanner;

public class java3135 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String str = sc.nextLine();
        String[] data_arr = str.split(" ");
        int a = Integer.parseInt(data_arr[0]); int b = Integer.parseInt(data_arr[1]);
        int n = Integer.parseInt(sc.nextLine());
        int[] arr = new int[n];
        for (int i=0; i<n; i++) {
            arr[i] = Integer.parseInt(sc.nextLine());
        }  
        
        int min_fav = Math.abs(a-b);
        for (int i=0; i<n; i++){
            min_fav = Math.min(min_fav, Math.abs(arr[i]-b)+1);
        }

        System.out.println(min_fav);
        
        return;
    }
}
