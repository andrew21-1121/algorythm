#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <string>
#include <sstream>

using namespace std;

bool cmp_pair(pair<int, string> p1, pair<int, string> p2) {
    if (p1.first != p2.first) {
        return p1.first > p2.first;
    } else {
        return (p1.second).compare(p2.second) < 0;
    }
}


int main() {
    int N;
    cin >> N;
    vector<string> names;

    map<string, int> name_mapping;
    
    for (int i=0; i<N; i++) {
        string temp_name;
        cin >> temp_name;
        name_mapping[temp_name] = i;
        names.push_back(temp_name);
    }
    cin.ignore();
    vector<pair<int, string>> popularity(N, {0, " "});
    for (int i=0; i<N; i++) {
        popularity[i].second = names[i];

        string input;
        getline(cin, input, '\n');


        stringstream ss(input);
        string name;
        while (getline(ss, name, ' ')){
            popularity[name_mapping[name]].first += 1;
        }        
    }
    sort(popularity.begin(), popularity.end(), cmp_pair);

    for (int i=0; i<N; i++) {
        cout << popularity[i].second << ' ' << popularity[i].first << '\n';
    }
}