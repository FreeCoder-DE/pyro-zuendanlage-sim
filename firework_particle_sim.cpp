#include <iostream>
#include <vector>
#include <cmath>
#include <iomanip>

struct Funke {
    std::string farbe;
    double x, y;
    double vx, vy;
};

int main() {
    std::cout << "=== C++ SILVESTER PARTIKEL-PHYSIK ENGINE 2026 ===\n\n";

    std::vector<Funke> funken = {
        {"Gold",  0.0, 12.0,  4.5,  6.0},
        {"Gruen", 0.0, 12.0, -3.8,  7.2},
        {"Blau",  0.0, 12.0,  2.1,  8.5},
        {"Silber",0.0, 12.0, -5.0,  5.5}
    };

    const double g = 9.81;   // Erdanziehung (m/s^2)
    const double dt = 0.25;  // Zeitschritt (Sekunden)

    for (int step = 1; step <= 4; ++step) {
        double zeit = step * dt;
        std::cout << "--- Zeit: " << std::fixed << std::setprecision(2) << zeit << " s ---\n";
        for (auto& f : funken) {
            f.x += f.vx * dt;
            f.y += f.vy * dt - 0.5 * g * dt * dt;
            f.vy -= g * dt;
            if (f.y < 0.0) f.y = 0.0;

            std::cout << std::left << std::setw(8) << f.farbe
                      << " | Position X: " << std::setw(6) << f.x << " m"
                      << " | Hoehe Y: " << std::setw(6) << f.y << " m\n";
        }
        std::cout << "\n";
    }
    return 0;
}
