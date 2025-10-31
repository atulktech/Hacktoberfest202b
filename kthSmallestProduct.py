// C++ program for the above approach
#include <bits/stdc++.h>
using namespace std;
#define int long long

// Function to check if count of elements
// greater than req in product array are
// more than K or not
bool check(int req, vector<int> posA,
           vector<int> posB, vector<int> negA,
           vector<int> negB, int K)
{
    // Stores the count of numbers less
    // than or equal to req
    int cnt = 0;

    // Case with both elements of A[] and
    // B[] are negative
    int first = 0;
    int second = negB.size() - 1;

    // Count number of pairs formed from
    // array A[] and B[] with both elements
    // negative and there product <= req
    while (first < negA.size()) {
        while (second >= 0
               && negA[first]
                          * negB[second]
                      <= req)
            second--;

        // Update cnt
        cnt += negB.size() - second - 1;
        first++;
    }

    // Case with both elements of A[] and
    // B[] are positive
    first = 0;
    second = posB.size() - 1;

    // Count number of pairs formed from
    // array A[] and B[] with both elements
    // positive and there product <= req
    while (first < posA.size()) {
        while (second >= 0
               && posA[first]
                          * posB[second]
                      > req)
            second--;

        // Update cnt
        cnt += second + 1;
        first++;
    }

    // Case with elements of A[] and B[]
    // as positive and negative respectively
    first = posA.size() - 1;
    second = negB.size() - 1;

    // Count number of pairs formed from
    // +ve integers of A[] and -ve integer
    // of array B[] product <= req
    while (second >= 0) {
        while (first >= 0
               && posA[first]
                          * negB[second]
                      <= req)
            first--;

        // Update cnt
        cnt += posA.size() - first - 1;
        second--;
    }

    // Case with elements of A[] and B[]
    // as negative and positive respectively
    first = negA.size() - 1;
    second = posB.size() - 1;

    // Count number of pairs formed from
    // -ve and +ve integers from A[] and
    // B[] with product <= req
    for (; first >= 0; first--) {
        while (second >= 0
               && negA[first]
                          * posB[second]
                      <= req)
            second--;

        // Update cnt
        cnt += posB.size() - second - 1;
    }

    // Return Answer
    return (cnt >= K);
}

// Function to find the Kth smallest
// number in array formed by product of
// any two elements from A[] and B[]
int kthSmallestProduct(vector<int>& A,
                       vector<int>& B,
                       int K)
{
    vector<int> posA, negA, posB, negB;

    // Loop to iterate array A[]
    for (const auto& it : A) {
        if (it >= 0)
            posA.push_back(it);
        else
            negA.push_back(it);
    }

    // Loop to iterate array B[]
    for (const auto& it : B)
        if (it >= 0)
            posB.push_back(it);
        else
            negB.push_back(it);

    // Stores the lower and upper bounds
    // of the binary search
    int l = LLONG_MIN, r = LLONG_MAX;

    // Stores the final answer
    int ans;

    // Find the kth smallest integer
    // using binary search
    while (l <= r) {

        // Stores the mid
        int mid = (l + r) / 2;

        // If the number of elements
        // greater than mid in product
        // array are more than K
        if (check(mid, posA, posB,
                  negA, negB, K)) {
            ans = mid;
            r = mid - 1;
        }
        else {
            l = mid + 1;
        }
    }

    // Return answer
    return ans;
}

// Driver Code
int32_t main()
{
    vector<int> A = { -4, -2, 0, 3 };
    vector<int> B = { 1, 10 };
    int K = 7;

    cout << kthSmallestProduct(A, B, K);

    return 0;
}
