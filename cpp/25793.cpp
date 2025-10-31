#include <iostream>
#include <cmath>

using namespace std;

int main() {
    ios_base :: sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    int T;
    cin >> T;

    for (int i=0; i<T; i++){
        long long r, c;
        cin >> r >> c;
        if (r > c) {swap(r, c);}
        long long white = ((-r*r*r + 3*c*r*r + r)/3);
        cout << white << ' '<< white-r << endl;
    }
}