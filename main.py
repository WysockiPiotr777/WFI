import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# FUNKCJA POMOCNICZA DO BEZPIECZNEGO WPISYWANIA DANYCH
# ==========================================
def pobierz_wartosc(komunikat, domyslna):
    while True:
        odp = input(f"{komunikat} (domyślnie {domyslna}): ")
        if odp.strip() == "":
            return domyslna
        try:
            return float(odp)
        except ValueError:
            print("❌ Błąd: Wpisz poprawną liczbę (używaj kropki '.' zamiast przecinka!).")


print("==================================================")
print("  SYMULATOR RZUTU 3D - KONFIGURACJA PARAMETRÓW  ")
print("==================================================")
print("Wciśnij [ENTER], aby zaakceptować wartość domyślną.\n")

# ==========================================
# 1. PARAMETRY ŚRODOWISKA
# ==========================================
print("--- ŚRODOWISKO ---")
g = pobierz_wartosc("Przyspieszenie grawitacyjne [m/s^2]", 9.81)
rho_powietrza = pobierz_wartosc("Gęstość powietrza [kg/m^3]", 1.225)
v_wiatru = pobierz_wartosc("Prędkość wiatru [m/s]", 5.0)
kat_wiatru_stopnie = pobierz_wartosc("Kierunek wiatru [stopnie, 0-360]", 0)

kat_wiatru = np.radians(kat_wiatru_stopnie)
wektor_wiatru = np.array([v_wiatru * np.cos(kat_wiatru), v_wiatru * np.sin(kat_wiatru), 0.0])

dt = 0.005
max_odbic = 3

# ==========================================
# 2. PARAMETRY KULI
# ==========================================
print("\n--- PRZEDMIOT (KULA) ---")
r = pobierz_wartosc("Promień kuli [m]", 0.05)

print("\nWybierz materiał kuli:")
print("1 - Kamień (gęstość: ~3000 kg/m^3)")
print("2 - Stal   (gęstość: ~7850 kg/m^3)")
print("3 - Złoto  (gęstość: ~19300 kg/m^3)")
wybor_mat = pobierz_wartosc("Twój wybór (1, 2 lub 3)", 2.0)

if wybor_mat == 1.0:
    rho_mat = 3000.0
    nazwa_mat = "Kamień"
elif wybor_mat == 3.0:
    rho_mat = 19300.0
    nazwa_mat = "Złoto"
else:
    rho_mat = 7850.0
    nazwa_mat = "Stal"

wspolczynnik_odbicia = pobierz_wartosc("Współczynnik odbicia [0.0 - 1.0]", 0.6)

# Pytamy o rotację dla efektu Magnusa
rot_x = pobierz_wartosc("Prędkość rotacji w osi X [rad/s]", 0.0)
rot_y = pobierz_wartosc("Prędkość rotacji w osi Y [rad/s] (podkręcenie pionowe)", 45.0)
rot_z = pobierz_wartosc("Prędkość rotacji w osi Z [rad/s] (podkręcenie boczne)", 0.0)
omega = np.array([rot_x, rot_y, rot_z])

# Parametry wyliczane
C_d = 0.47
objetosc = (4 / 3) * np.pi * r ** 3
masa = objetosc * rho_mat
pole_przekroju = np.pi * r ** 2

# ==========================================
# 3. WARUNKI RZUTU
# ==========================================
print("\n--- WARUNKI RZUTU ---")
v0 = pobierz_wartosc("Prędkość początkowa [m/s]", 30.0)
kat_elewacji_stopnie = pobierz_wartosc("Kąt wyrzutu w górę [stopnie, 0-90]", 45)
kat_azymutu_stopnie = pobierz_wartosc("Kąt odchylenia w poziomie [stopnie, 0-90]", 0.0)

# Ograniczenie (clamping) kąta azymutu do przedziału 0 - 90
kat_azymutu_stopnie = max(0.0, min(90.0, kat_azymutu_stopnie))

kat_elewacji = np.radians(kat_elewacji_stopnie)
kat_azymutu = np.radians(kat_azymutu_stopnie)

# Początkowe wektory
polozenie = np.array([0.0, 0.0, 0.0])
predkosc = np.array([
    v0 * np.cos(kat_elewacji) * np.cos(kat_azymutu),
    v0 * np.cos(kat_elewacji) * np.sin(kat_azymutu),
    v0 * np.sin(kat_elewacji)
])

# Listy do wykresu
historia_x = [polozenie[0]]
historia_y = [polozenie[1]]
historia_z = [polozenie[2]]

print("\nRozpoczynam symulację... Proszę czekać.\n")

# ==========================================
# 4. GŁÓWNA PĘTLA SYMULACJI
# ==========================================
licznik_odbic = 0

while licznik_odbic <= max_odbic:
    F_grawitacji = np.array([0.0, 0.0, -masa * g])

    v_wzgledna = predkosc - wektor_wiatru
    v_wzgledna_wartosc = np.linalg.norm(v_wzgledna)

    if v_wzgledna_wartosc > 0:
        kierunek_oporu = -v_wzgledna / v_wzgledna_wartosc
        wartosc_oporu = 0.5 * rho_powietrza * pole_przekroju * C_d * (v_wzgledna_wartosc ** 2)
        F_oporu = kierunek_oporu * wartosc_oporu
    else:
        F_oporu = np.array([0.0, 0.0, 0.0])

    stala_magnusa = 0.5 * rho_powietrza * np.pi * r ** 3
    F_magnusa = stala_magnusa * np.cross(omega, v_wzgledna)

    F_calkowita = F_grawitacji + F_oporu + F_magnusa
    przyspieszenie = F_calkowita / masa

    predkosc = predkosc + przyspieszenie * dt
    polozenie = polozenie + predkosc * dt

    if polozenie[2] < 0:
        polozenie[2] = 0.0
        predkosc[2] = -predkosc[2] * wspolczynnik_odbicia
        predkosc[0] *= 0.8
        predkosc[1] *= 0.8
        licznik_odbic += 1

        if predkosc[2] < 0.5:
            break

    historia_x.append(polozenie[0])
    historia_y.append(polozenie[1])
    historia_z.append(polozenie[2])

# ==========================================
# 5. WIZUALIZACJA I PODSUMOWANIE
# ==========================================
calkowity_dystans = np.sqrt(polozenie[0] ** 2 + polozenie[1] ** 2)

print("==================================================")
print("  PODSUMOWANIE ZMIENNYCH SYMULACJI")
print("==================================================")
print("--- Środowisko ---")
print(f"Grawitacja:           {g} m/s^2")
print(f"Gęstość powietrza:    {rho_powietrza} kg/m^3")
print(f"Prędkość wiatru:      {v_wiatru} m/s (pod kątem: {kat_wiatru_stopnie}°)")
print("\n--- Przedmiot ---")
print(f"Materiał kuli:        {nazwa_mat} (gęstość: {rho_mat} kg/m^3)")
print(f"Promień kuli:         {r} m")
print(f"Masa kuli:            {masa:.2f} kg")
print(f"Współczynnik odbicia: {wspolczynnik_odbicia}")
print(f"Rotacja (Magnus):     X={rot_x}, Y={rot_y}, Z={rot_z} rad/s")
print("\n--- Rzut ---")
print(f"Prędkość początkowa:  {v0} m/s")
print(f"Kąt elewacji (w górę):{kat_elewacji_stopnie}°")
print(f"Kąt azymutu (w bok):  {kat_azymutu_stopnie}°")
print("==================================================")
print(f"✅ Symulacja zakończona!")
print(f"📏 Całkowity dystans w poziomie: {calkowity_dystans:.2f} metrów")
print("==================================================")

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

ax.plot(historia_x, historia_y, historia_z, label='Trajektoria lotu', color='b', linewidth=2)
ax.scatter([0], [0], [0], color='g', s=50, label='Punkt startu')
ax.scatter([polozenie[0]], [polozenie[1]], [polozenie[2]], color='r', s=50, label='Punkt upadku')

ax.set_xlabel('Oś X - Odległość (m)')
ax.set_ylabel('Oś Y - Odchylenie (m)')
ax.set_zlabel('Oś Z - Wysokość (m)')
ax.set_title(f'Symulacja rzutu 3D ({nazwa_mat})')
ax.legend()

plt.show()