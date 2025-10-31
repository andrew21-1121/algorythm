#include <iostream>
#include <queue>
#include <string>

using namespace std;

int n, m = 0;
int map[1000][1000] = {0};
bool visited[1000][1000] = {false};
int dp[1000][1000] = {-1000001};
int wall[4] = {0};

string bfs(void) {
    //마지막 방에 도달 가능한가?
    if ((wall[0]==wall[2] && wall[3]-wall[1] == m)||(wall[1]==wall[3] && wall[2]-wall[0] == n)){
        return "Entity";
    }

    queue<pair<int, int>> que;

    que.push({1, 1});
    visited[1][1] = true;
    dp[1][1] = map[1][1];

    while (!que.empty()){
        pair<int, int> curr = que.front();
        int i = curr.first; 
        int j = curr.second;
        que.pop();

        //오른쪽 탐색 (지도 범위 내이며, 막혀있지 않은 경우)
        if ((j+1 <= m) && (wall[0] == wall[2] || (wall[1] == wall[3] && ((j+1 == wall[1] && (wall[0]<=i && i<wall[2])))))){
            if (!visited[i][j+1]) {
                que.push(pair<int, int> {i, j+1});
                visited[i][j+1] = true;
            }
            dp[i][j+1] = max(dp[i][j+1], dp[i][j]+map[i][j+1]);
        }
        //아래쪽 탐색 (지도 범위 내이며, 막혀있지 않은 경우)
        if ((i+1 <= n) && (wall[1] == wall[3] || (wall[0] == wall[2] && ((i+1 == wall[0] && (wall[1]<=j && j<wall[3])))))){
            if (!visited[i+1][j]) {
                que.push(pair<int, int> {i+1, j});
                visited[i+1][j] = true;
            }
            dp[i+1][j] = max(dp[i+1][j], dp[i][j]+map[i+1][j]);
        }
    }

    return to_string(dp[n][m]);
}



int main(void) {
    cin >> n >> m;
    for (int i = 1; i < n+1; i++) {
        for (int j = 1; j < m+1; j++) {
            cin >> map[i][j];
        }
    }
    for (int i = 0; i < 4; i++) {
        cin >> wall[i];
    }

    cout << bfs();
}