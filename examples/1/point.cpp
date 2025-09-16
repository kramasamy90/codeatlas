#include "point.h"
#include <ostream>
#include <cmath>

// ---- Point<T> method definitions ----

template <typename T>
Point<T>::Point() : x(0), y(0) {}

template <typename T>
Point<T>::Point(T x_, T y_) : x(x_), y(y_) {}

template <typename T>
T Point<T>::distance_to(const Point& other) const {
    const T dx = x - other.x;
    const T dy = y - other.y;
    using std::sqrt;
    return static_cast<T>(sqrt(dx * dx + dy * dy));
}

template <typename T>
std::ostream& operator<<(std::ostream& os, const Point<T>& p) {
    os << '(' << p.x << ", " << p.y << ')';
    return os;
}

// ---- Explicit instantiations ----
// Keep these in sync with the types you actually use.
// For this toy, main.cpp uses Point<double>.
template class Point<double>;
template std::ostream& operator<< <double>(std::ostream&, const Point<double>&);

