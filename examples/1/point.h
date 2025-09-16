#pragma once
#include <iosfwd>   // forward-declare std::ostream

// Simple 2D point template (we'll explicitly instantiate for double)

namespace foo{
template <typename T>
class Point {
public:
    T x, y;
    int l;

    Point();                // default (0,0)
    Point(T x, T y);        // value ctor

    T distance_to(const Point& other) const;
};

// stream printing: (x, y)
template <typename T>
std::ostream& operator<<(std::ostream& os, const Point<T>& p);

}