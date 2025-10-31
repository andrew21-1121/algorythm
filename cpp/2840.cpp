#include <iostream>
#include <vector>
#include <set>

using namespace std;

int N, K;

class Wheel {
    private:
    int curr_idx = 0;
    int N;
    vector<char> wheel_arr;
    set<char> char_set;

    public:
    Wheel(int N) {
        this->N = N;
        this->wheel_arr = vector<char>(N, '?');
    }

    void spin(int s) {
        this->curr_idx = (N + this->curr_idx - (s%N))%N;
    }

    bool is_invalid(char a) {
        if (wheel_arr[curr_idx] == '?' || wheel_arr[curr_idx] == a) {
            if (wheel_arr[curr_idx] != a && this->char_set.find(a) != this->char_set.end()) {
                return true;
            } else {
                return false;
            }
        } else {return true;}
    }

    void write(char a) {
        wheel_arr[curr_idx] = a;
        this->char_set.insert(a);
    }

    void print_wheel(){
        for (int i=0; i<N; i++) {
            cout << wheel_arr[(curr_idx+i)%N];
        }
        cout << '\n';
    }
};

int main() {
    cin >> N >> K;

    Wheel wheel(N);

    for (int i=0; i<K; i++){
        int s; char a;
        cin >> s >> a;
        wheel.spin(s);
        if (wheel.is_invalid(a)) {
            cout << '!'; return 0;
        } else {
            wheel.write(a);
        }
    }
    wheel.print_wheel();
    return 0;
}