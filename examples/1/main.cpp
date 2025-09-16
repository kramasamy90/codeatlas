#include <iostream>
#include "point.h"

// Free function (not part of the class) defined in this translation unit.
// It works for any Point<T> the program has definitions for.
template <typename T>
T distance_between(const Point<T>& a, const Point<T>& b) {
    return a.distance_to(b);
}

int main() {
    Point<double> p1(3.0, 4.0);
    Point<double> p2(0.0, 0.0);

    std::cout << "p1 = " << p1 << "\n";
    std::cout << "p2 = " << p2 << "\n";

    std::cout << "member distance: " << p1.distance_to(p2) << "\n";
    std::cout << "free distance_between: " << distance_between(p1, p2) << "\n";

    return 0;
}

