#include <iostream>
#include <vector>
#include <queue>

using namespace std;

struct edge {
    int i;
    int j;
    int dir;
};


pair<int, int> get_parent(int x, int y, vector<vector<pair<int, int>>> &parent) {
    // cout << "get_parent " << x << ' ' << y << endl;
    if (parent[x][y].first == -1 && parent[x][y].second == -1) {
        // cout << "parent " << x << ' ' << y << endl; 
        return make_pair(x, y); // parent가 없다면 자기 자신 반환
    }
    
    vector<pair<int, int>> visited; // visited인 정점마다 가장 위 parent에 다시 연결하기 위한 visited

    while (!(parent[x][y].first == -1 && parent[x][y].second == -1)){
        // cout << "c " << x << ' ' << y << endl;
        visited.push_back(make_pair(x, y));
        int prev_x = x; int prev_y = y; 
        x = parent[prev_x][prev_y].first; 
        y = parent[prev_x][prev_y].second;
        // cout << "n " << x << ' ' << y << endl;
    }
    for (int i=0; i<visited.size(); i++) parent[visited[i].first][visited[i].second] = make_pair(x, y);
    // cout << "parent " << x << ' ' << y << endl;
    return make_pair(x, y);
}

void connect(pair<int, int> p1, pair<int, int> p2, vector<vector<pair<int, int>>> &parent){
    // cout << "connected " << p1.first << ' ' << p1.second << " " << p2.first << ' ' << p2.second << endl;
    if (p1.first < p2.first) {
        parent[p2.first][p2.second] = p1; 
    } else if (p1.first == p2.first) {
        if (p1.second <= p2.second) {parent[p2.first][p2.second] = p1;}
        else {parent[p1.first][p1.second] = p2;}
    } else {
        parent[p1.first][p1.second] = p2;
    }
}

//==========주요 구현============
void solve() {
    int r, c;
    cin >> r >> c;
    vector<vector<edge>> edges(5, vector<edge>(0));   
    int used_edges = 0;

    vector<vector<pair<int, int>>> parent(r, vector<pair<int, int>>(c, make_pair(-1, -1)));

    int res = 0;
    for (int i=0; i<r; i++){
        for (int j=0; j<c-1; j++){
            int v;
            cin >> v;
            edges[v].push_back({i, j, 0}); // edge저장

            if (v==1) {
                pair <int, int> p1 = get_parent(i, j, parent);
                pair <int, int> p2 = get_parent(i, j+1, parent);
                if (p1!=p2) {connect(p1, p2, parent); res += v; used_edges += 1;}
            }
        }
    }
    for (int i=0; i<r-1; i++){
        for (int j=0; j<c; j++){
            int v;
            cin >> v;
            edges[v].push_back({i, j, 1}); // edge저장
            
            if (v==1) {
                pair <int, int> p1 = get_parent(i, j, parent);
                pair <int, int> p2 = get_parent(i+1, j, parent);
                if (p1!=p2) {connect(p1, p2, parent); res += v; used_edges += 1;}
            }
        }
    }
    for (int v=2; v<=4; v++) {
        for (int i=0; i<edges[v].size(); i++){
            edge curr_edge = edges[v][i];
            // cout << "check " << curr_edge.i << ' ' << curr_edge.j << ' ' << v << ' ' << curr_edge.dir << endl;
            if (curr_edge.dir == 0) {
                int i = curr_edge.i; int j = curr_edge.j;
                pair <int, int> p1 = get_parent(i, j, parent);
                pair <int, int> p2 = get_parent(i, j+1, parent);
                if (p1!=p2) {connect(p1, p2, parent); res += v; used_edges += 1;}
            }
            if (curr_edge.dir == 1) {
                int i = curr_edge.i; int j = curr_edge.j;
                pair <int, int> p1 = get_parent(i, j, parent);
                pair <int, int> p2 = get_parent(i+1, j, parent);
                if (p1!=p2) {connect(p1, p2, parent); res += v; used_edges += 1;}
            }
            if (used_edges == (c*r-1)) {cout << res << endl; return;}
        }
    }
    
}



int main(){
    int T;
    cin >> T;
    for (int i=0; i<T; i++) solve();
}