#include <iostream>

using namespace std;

int main() {
    long long n;
    cin >> n;

    long long A, B, C, D, E, F;
    cin >> A >> B >> C >> D >> E >> F;

    long long X = 0;
    for (long long i = n/F*F+1; i < n+1; i++){
        if (i%A==0) X = X + i;
        if (i%B==0) X = X % i;
        if (i%C==0) X = X & i;
        if (i%D==0) X = X ^ i;
        if (i%E==0) X = X | i;
        if (i%F==0) X = X >> i;
    }
    cout << X << '\n';
    // cout << (64>>64);
}