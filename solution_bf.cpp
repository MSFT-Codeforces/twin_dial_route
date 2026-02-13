#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>

using namespace std;

/*
Brute-force baseline solution.

Enumerates every possible placement by iterating over all permutations of the 2n distinct
gear-cores assigned to the 2n distinct slots:
[A1..An, Z1..Zn].

This is (2n)! placements, so it is only feasible for small n.
It is intentionally non-optimal and meant as a correctness baseline.
*/

static const int64_t mod = 1000000007LL;

static inline int64_t absDiff(int64_t x, int64_t y) {
    return (x >= y) ? (x - y) : (y - x);
}

static int64_t placementEnergy(const vector<int64_t> &b, const vector<int> &perm, int n) {
    int m = 2 * n;
    (void)m;

    int64_t energy = 0;

    // Amber dial contribution: sum_{i=2..n} |A_i - A_{i-1}|
    int64_t aPrev = b[perm[0]];
    for (int i = 1; i < n; i++) {
        int64_t aCur = b[perm[i]];
        energy += absDiff(aCur, aPrev);
        aPrev = aCur;
    }

    // Azure dial contribution: sum_{i=2..n} |Z_i - Z_{i-1}|
    int64_t zPrev = b[perm[n]];
    for (int i = n + 1; i < 2 * n; i++) {
        int64_t zCur = b[perm[i]];
        energy += absDiff(zCur, zPrev);
        zPrev = zCur;
    }

    return energy;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        int m = 2 * n;

        vector<int64_t> b(m);
        for (int i = 0; i < m; i++) {
            cin >> b[i];
        }

        vector<int> perm(m);
        iota(perm.begin(), perm.end(), 0);

        int64_t bestEnergy = numeric_limits<int64_t>::max();
        int64_t ways = 0;

        // Enumerate all bijections from gear-cores to slots.
        do {
            int64_t e = placementEnergy(b, perm, n);
            if (e < bestEnergy) {
                bestEnergy = e;
                ways = 1;
            } else if (e == bestEnergy) {
                ways++;
                if (ways >= mod) {
                    ways -= mod;
                }
            }
        } while (next_permutation(perm.begin(), perm.end()));

        cout << bestEnergy << " " << (ways % mod) << "\n";
    }

    return 0;
}