#include <iostream>
#include <unordered_map>
#include <cstdlib>

using namespace std;

struct coor {
    int r;
    int c;
};

int solve(unordered_map<char, coor> &key_loc) {
    string dests;
    cin >> dests;
    int res = dests.size();

    coor prev = key_loc[dests[0]];
    coor curr;
    for (int i=1; i<dests.size(); i++) {
        curr = key_loc[dests[i]];
        cout << curr.r << ' ' << curr.c << ' ' << res << '\n';
        //세로 이동 계산
        res += 2*abs(prev.r - curr.r);
        //가로 이동 계산
        if ((prev.r < curr.r && prev.c > curr.c)||(prev.r > curr.r && prev.c < curr.c)) {
            res += 2*max(0, abs(prev.c - curr.c) - abs(prev.r - curr.r));
        } else {
            res += 2*abs(prev.c - curr.c);
        }

        prev = curr;
    }

    return res;
}

int main() {
    int T;
    cin >> T;

    unordered_map<char, coor> key_loc;
    key_loc = {
        {'Q', {0, 0}},
        {'W', {0, 1}},
        {'E', {0, 2}},
        {'R', {0, 3}},
        {'T', {0, 4}},
        {'Y', {0, 5}},
        {'U', {0, 6}},
        {'I', {0, 7}},
        {'O', {0, 8}},
        {'P', {0, 9}},
        {'A', {1, 0}},
        {'S', {1, 1}},
        {'D', {1, 2}},
        {'F', {1, 3}},
        {'G', {1, 4}},
        {'H', {1, 5}},
        {'J', {1, 6}},
        {'K', {1, 7}},
        {'L', {1, 8}},
        {'Z', {2, 0}},
        {'X', {2, 1}},
        {'C', {2, 2}},
        {'V', {2, 3}},
        {'B', {2, 4}},
        {'N', {2, 5}},
        {'M', {2, 6}}
    };

    for (int i=0; i<T; i++){
        cout << solve(key_loc) << '\n';
    }
}