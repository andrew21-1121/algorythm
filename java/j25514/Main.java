package j25514;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.util.LinkedList;
import java.util.Queue;


public class Main {
    public static int[][] dir = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
    public static int[][] board = new int[5][5];


    static class Student {
        // 1. 방향 받으면 방향 대로 걷기, 뛰기
        public int r;
        public int c;
        Student(int r, int c) {
            this.c = c;
            this.r = r;
        }
        public Student walk(int d){
            if ((0<= r+dir[d][0] && r+dir[d][0] < 5) && (0<= c+dir[d][1] && c+dir[d][1] < 5) && board[r+dir[d][0]][c+dir[d][1]] != -1) return new Student(r+dir[d][0], c+dir[d][1]);
            else return null;
        }
        public Student run(int d) {
            int dr, dc;
            dr = dir[d][0]; dc = dir[d][1];
            int k = 0;
            while ((0<= r+dr*(k+1) && r+dr*(k+1) < 5) && (0<= c+dc*(k+1) && c+dc*(k+1) < 5) && board[r+dr*(k+1)][c+dc*(k+1)] != -1 && board[r+dr*k][c+dc*k] != 7){
                k+=1;
            }
            if (k==0 || k==1) return null;
            else return new Student(r+dr*k, c+dc*k);
        }

    }

    public static int[] bfs(int r, int c, int dest){
        //시작 위치, 목적지 받고, 도착 위치, 이동 횟수 리턴
        /*시작 위치 넣으면 목적지 도착시까지 bfs 탐색, 이동 횟수를 카운트해야함
         * 모든 이동은 16번이 최대. 이 이상 넘어가면 갈 수 없는 목적지에 대해 무한루프 일으킴
         * === 구현 ===
         * 이동 횟수 카운트를 위해 curr 큐, next 큐 나누기 next 큐를 curr 큐로 바꿀 때마다 이동 횟수 +1
        */
        // System.out.println("bfs "+dest);
        Queue<Student> currQ = new LinkedList<>();
        Queue<Student> nextQ = new LinkedList<>();
        int move = 0;
        boolean[][] visited = new boolean[5][5];
        for (int i=0; i<5; i++) for (int j=0; j<5; j++) visited[i][j] = false;
        
        nextQ.add(new Student(r, c));
        while (nextQ.size() != 0) {
            currQ = nextQ; nextQ = new LinkedList<>();
            move += 1;
            // System.out.println("move "+move);
            while (currQ.size() != 0) {
                Student popped = currQ.poll();
                visited[popped.r][popped.c] = true;
                // System.out.println("현재 좌표" + popped.r+" "+popped.c);
                for (int d=0; d<4; d++) {
                    Student walked = popped.walk(d);
                    if (walked != null){
                        if (board[walked.r][walked.c] == dest) {int [] res = {walked.r, walked.c, move}; return res;} 
                        if (!visited[walked.r][walked.c]) nextQ.add(walked);
                    }
                    Student run = popped.run(d);
                    if (run != null) {
                        if (board[run.r][run.c] == dest) {int [] res = {run.r, run.c, move}; return res;}
                        if (!visited[run.r][run.c]) nextQ.add(run);
                    }
                }
            }
            if (move > 25) break;
        }
        int [] res = {-1, -1, -1}; return res;
    }

    public static void main(String[] args) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));
        
        for (int i=0; i<5; i++) {
            String[] temp = br.readLine().split(" ");
            for (int j=0; j<5; j++) {
                board[i][j] = Integer.parseInt(temp[j]);
            }
        }
        String[] temp = br.readLine().split(" ");
        int r = Integer.parseInt(temp[0]);
        int c = Integer.parseInt(temp[1]);

        int[] returned; int res = 0;
        for (int i=1; i<7; i++) {
            returned = bfs(r, c, i);
            if (returned[2] == -1) {res = -1; break;}
            r = returned[0]; c = returned[1]; 
            res += returned[2];
        }
        bw.write(res+"");
        bw.flush();
        bw.close();
    }
}