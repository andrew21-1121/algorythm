#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
#include <cmath>

using namespace std;

int INF = 1000001;
int N, M, T, D;
vector<vector<int>> dir = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};

void print_vector(vector<vector<int>> &vec){
    for (int i=0; i<vec.size(); i++){
        for (int j=0; j<vec[0].size(); j++) {
            if (vec[i][j] != INF) cout << vec[i][j] << ' ';
            else cout << "F" << ' ';
        }
        cout << '\n';
    }
    cout << "==============\n";
}

void getback_visit(int i, int j, int prev_dir, vector<vector<int>> &min_getback, vector<vector<int>> &int_map){
    for (int d=0; d<4; d++){
        if (d == (prev_dir+2)%4) continue;
        int ni = i+dir[d][0];
        int nj = j+dir[d][1];

        if (0 <= ni && ni < N && 0 <= nj && nj < M) {
            int height_diff = abs(int_map[i][j]-int_map[ni][nj]);
            int time_diff = 0;
            bool available = true;
            // 돌아올 때 걸리는 시간 차이
            if (height_diff > T) {
                available = false;
            } else if (int_map[i][j] <= int_map[ni][nj]) {
                time_diff = 1;
            } else {
                time_diff = pow(height_diff, 2);
            }
            // cout << "크아악 " << i << ' ' << j << ' ' << ni << ' ' << nj << ' ' << min_getback[i][j] << ' ' << time_diff << ' ' << min_getback[ni][nj] << '\n';
            // 더 적은 시간이 걸리면 갱신 밑 접근
            if (available && min_getback[i][j] +time_diff <= D && min_getback[ni][nj] > min_getback[i][j] + time_diff) {
                min_getback[ni][nj] = min_getback[i][j] + time_diff;
                getback_visit(ni, nj, d, min_getback, int_map);
            }
        }
    }
}


int max_height = 0;
void visit(int i, int j, int prev_dir, vector<vector<int>> &time, vector<vector<int>> &min_getback, vector<vector<int>> &int_map) {
    // cout << "visit " << i << ' ' << j << ' ' << prev_dir << ' ' << time[i][j] << ' ' << max_height << '\n';
    for (int d=0; d<4; d++){
        if (d == (prev_dir+2)%4) continue;
        int ni = i+dir[d][0];
        int nj = j+dir[d][1];
        // cout << "move " << ni << ' ' << nj << ' ' << d << '\n';

        if (0 <= ni && ni < N && 0 <= nj && nj < M) {
            int height_diff = 0;
            int time_diff = 0;
            bool available = true;
            height_diff = abs(int_map[i][j]-int_map[ni][nj]);
            // height diff 처리
            if (height_diff > T) {
                available = false;
            } else if (int_map[i][j] >= int_map[ni][nj]) {
                time_diff = 1;
            } else {
                time_diff = pow(height_diff, 2);
            }
            // cout << "check " << height_diff << ' ' << available << ' ' << time[i][j] << ' ' << time_diff << ' ' << D << ' ' << time[ni][nj] << '\n';
            // time_diff 처리
            if (available && ((time[i][j] + time_diff + min_getback[ni][nj]) <= D)) {
                if (time[ni][nj] > time[i][j] + time_diff) {
                    time[ni][nj] = time[i][j] + time_diff;
                    max_height = max(max_height, int_map[ni][nj]);
                    visit(ni, nj, d, time, min_getback, int_map);
                }
            }
        }
    }
}


int main() {
    ios_base::sync_with_stdio(0); 
    cin.tie(0);

    cin >> N >> M >> T >> D;

    vector<string> string_map(N);
    for (int i=0; i<N; i++) cin >> string_map[i];

    vector<vector<int>> int_map(N, vector<int>(M, 0));
    for (int i=0; i<N; i++){
        for (int j=0; j<M; j++){
            if ((int)(string_map[i][j]) < (int)'a') int_map[i][j] = (int)(string_map[i][j] - 'A');
            else int_map[i][j] = int(string_map[i][j] - 'a') + 26;
        }
    }

    // 돌아가는데 걸리는 최소한의 시간
    vector<vector<int>> min_getback(N, vector<int>(M, INF));
    min_getback[0][0] = 0;

    getback_visit(0, 0, 0, min_getback, int_map);

    // 호텔에서 이동
    vector<vector<int>> time(N, vector<int>(M, INF));
    time[0][0] = 0;

    visit(0, 0, 0, time, min_getback, int_map);

    
    // print_vector(int_map);
    // print_vector(min_getback);
    // print_vector(time);

    cout << max_height << '\n';
    return 0;
}