#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct obsticle {
    int height;
    int idx;
};

struct bird {
    int w;
    int idx;
    int total_score;
};

bool cmp_obs(obsticle o1, obsticle o2) {
    if (o1.height != o2.height) return o1.height < o2.height;
    else return o1.idx < o2.idx;
}


int main() {
    int N;
    cin >> N;

    vector<obsticle> obsticles(N, {0, 0});
    for (int i=0; i<N; i++) cin >> obsticles[i].height;
    for (int i=0; i<N; i++) {
        int down;
        cin >> down;
        obsticles[i].height -= down;
        obsticles[i].idx = i;
    }
    // for (int i=0; i<N; i++) cout << obsticles[i].height << ' ';
    // cout << '\n';

    sort(obsticles.begin(), obsticles.end(), cmp_obs);

    // for (int i=0; i<N; i++) cout << obsticles[i].height << ' ';
    // cout << '\n';

    int Q;
    cin >> Q;

    vector<bird> birds(Q, {0, 0, N});
    for (int i=0; i<Q; i++) {
        birds[i].idx = i;
        cin >> birds[i].w;
    }
    sort(birds.begin(), birds.end(), [](bird b1, bird b2) {return b1.w < b2.w;});

    // 각 bird에 대한 total_score 구하기
    vector<bird>::iterator bird_iter = birds.begin();
    int curr_score = N;
    int min_blocked = N;
    for (int i=0; i<N; i++) {
        while (bird_iter != birds.end() && bird_iter->w <= obsticles[i].height) {
            bird_iter->total_score = min(curr_score, min_blocked);
            bird_iter++;
        }
        if (bird_iter == birds.end()) break;
        curr_score-=1;
        min_blocked = min(min_blocked, obsticles[i].idx);
    }
    while (bird_iter != birds.end()) {
        bird_iter->total_score = 0;
        bird_iter++;
    }

    sort(birds.begin(), birds.end(), [](bird b1, bird b2){return b1.idx < b2.idx;});
    for (vector<bird>::iterator it = birds.begin(); it!=birds.end(); it++) {
        cout << it->total_score << '\n';
    }
}