#include <iostream>
using namespace std;

int main() {
    int n;
    cout << "Enter number of elements: ";
    cin >> n;

    float A[50], B[50], U[50], I[50], C[50];

    cout << "Enter fuzzy set A: ";
    for (int i = 0; i < n; i++) cin >> A[i];

    cout << "Enter fuzzy set B: ";
    for (int i = 0; i < n; i++) cin >> B[i];

    // Fuzzy Union: max(A, B)
    cout << "\nUnion: ";
    for (int i = 0; i < n; i++) {
        U[i] = max(A[i], B[i]);
        cout << U[i] << " ";
    }

    // Fuzzy Intersection: min(A, B)
    cout << "\nIntersection: ";
    for (int i = 0; i < n; i++) {
        I[i] = min(A[i], B[i]);
        cout << I[i] << " ";
    }

    // Fuzzy Complement: 1 - A
    cout << "\nComplement of A: ";
    for (int i = 0; i < n; i++) {
        C[i] = 1 - A[i];
        cout << C[i] << " ";
    }

    return 0;
}
