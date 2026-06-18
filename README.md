# Symulator Rzutu Ukośnego 3D w Pythonie 🚀

## 📖 O projekcie
Ten projekt to zaawansowana symulacja numeryczna rzutu ukośnego w przestrzeni trójwymiarowej. Program nie tylko wylicza idealną parabolę, ale uwzględnia realistyczne zjawiska fizyczne, z którymi spotykamy się w prawdziwym świecie. Został stworzony w ramach projektu z przedmiotu Wstęp do fizyki.

## ✨ Główne funkcje programu
* **Opór powietrza:** Obliczany na podstawie gęstości środowiska, pola przekroju i prędkości względem wiatru.
* **Efekt Magnusa:** Uwzględnienie rotacji kuli w 3 osiach, co pozwala na symulowanie lotu podkręconego (topspin, backspin, sidespin).
* **Wiatr 3D:** Możliwość ustawienia siły i kierunku wiatru (w stopniach).
* **Mechanika odbić:** Nieidealnie sprężyste odbicia od podłoża z uwzględnieniem strat energii pionowej i poziomej (tarcie).
* **Wbudowane materiały:** Szybki wybór materiału rzucanej kuli (Kamień, Stal, Złoto), co automatycznie przelicza jej masę z promienia i gęstości.
* **Wizualizacja 3D:** Generowanie interaktywnego wykresu przestrzennego po zakończeniu symulacji.

## 🛠️ Wymagania i instalacja
Do uruchomienia programu potrzebny jest język Python w wersji 3.x oraz dwie zewnętrzne biblioteki do obliczeń wektorowych i wizualizacji.

Aby zainstalować wymagane biblioteki, wpisz w terminalu:
```bash
pip install numpy matplotlib
