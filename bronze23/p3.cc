#include <iostream>
#include <vector>

int main() {
    int n, q;
    std::cin >> n >> q;

    std::vector<int> c(n);
    for (int i = 0; i < n; i++) {
        std::cin >> c[i];
    }

    std::vector<int> t(n);
    for (int i = 0; i < n; i++) {
        std::cin >> t[i];
    }

    for (int i = 0; i < q; i++) {
        int num, s;
        std::cin >> num >> s;

        int total = 0;
        for (int j = 0; j < n; j++) {
            if (t[j] + s < c[j]) {
                total += 1;
            }
        }

        if (total >= num) {
            std::cout << "YES" << std::endl;
        } else {
            std::cout << "NO" << std::endl;
        }
    }

    return 0;
}

