#include <iostream>
#include <vector>
#include <string>
#include <thread>
#include <chrono>

struct Effekt {
    std::string name;
    std::string kategorie;
};

int main() {
    std::vector<Effekt> show = {
        {"Wunderkerzen & Brummer", "F1"},
        {"Blau-Silberne Rakete", "F2"},
        {"Silber-Kometen-Fächer", "F3"},
        {"Goldene Kugelbombe Finale", "F4"}
    };

    std::cout << "=== PYROTECHNIK-ZUENDANLAGE (C++) ===" << std::endl;

    for (int i = 0; i < show.size(); i++) {
        std::cout << "[" << show[i].kategorie << "] Zuende: " << show[i].name << "..." << std::endl;
        std::this_thread::sleep_for(std::chrono::seconds(1));
        std::cout << ">>> BOOM! Effekt aktiv! <<<\n" << std::endl;
    }

    std::cout << "Alle " << show.size() << " Effekte sicher gezuendet!" << std::endl;
    return 0;
}
