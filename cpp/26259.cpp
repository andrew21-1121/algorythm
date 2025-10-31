#include <iostream>
#include <vector>

using namespace std;

int INF = 2000000000;
int n, m = 0;
int map[1000][1000] = {0};
int wall[4] = {0};

bool blocked(int i, int j, char dir) {
    if (dir == 'd') {
        if (wall[0] == wall[2] && i == wall[0] && wall[1] <= j && j < wall[3]) {return true;}
        else {return false;}
    }
    if (dir == 'r') {
        if (wall[1] == wall[3] && j == wall[1] && wall[0] <= i && i < wall[2]) {return true;}
        else {return false;}
    }
    else {return false;}
}

int main(void) {
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> map[i][j];
        }
    }
    for (int i = 0; i < 4; i++) {
        cin >> wall[i];
    }

    if (wall[0] > wall[2]) swap(wall[0], wall[2]);
    if (wall[1] > wall[3]) swap(wall[1], wall[3]);

    vector<vector<int>> dp(n, vector<int>(m, -INF));
    //dp 처리
    dp[0][0] = map[0][0];
    for (int i = 0; i<n; i++){
        for (int j =0; j<m; j++){
            cout << i << ' ' << j << ' ' << dp[i][j] << endl;
            if (dp[i][j] == -INF) {continue;}
            if ((i+1 < n) && !blocked(i, j, 'd')) {
                dp[i+1][j] = max(dp[i+1][j], dp[i][j]+map[i+1][j]);
            }
            if ((j+1 < m) && !blocked(i, j, 'r')) {
                dp[i][j+1] = max(dp[i][j+1], dp[i][j]+map[i][j+1]);
            }
        }
    }
    if (dp[n-1][m-1] == -INF) {cout << "Entity" << endl;}
    else {cout << dp[n-1][m-1];}
}