#include <iostream>
using namespace std;

int main() {
    int m, n, p;
    cout << "Enter size of relation R (m x n): ";
    cin >> m >> n;
    cout << "Enter size of relation S (n x p): ";
    cin >> p;

    float R[10][10], S[10][10], T[10][10];

    cout << "Enter relation R:\n";
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            cin >> R[i][j];

    cout << "Enter relation S:\n";
    for (int i = 0; i < n; i++)
        for (int j = 0; j < p; j++)
            cin >> S[i][j];

    // Fuzzy composition: T = R o S using max-min
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < p; j++) {
            float max_val = 0;
            for (int k = 0; k < n; k++)
                max_val = max(max_val, min(R[i][k], S[k][j]));
            T[i][j] = max_val;
        }
    }

    cout << "\nFuzzy Relation (R o S):\n";
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < p; j++)
            cout << T[i][j] << " ";
        cout << endl;
    }

    return 0;
}
