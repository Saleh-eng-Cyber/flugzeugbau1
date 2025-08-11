import pandas as pd
import matplotlib.pyplot as plt

daten = pd.read_csv(r"C:\Users\saleh\OneDrive\Desktop\CAD\lernplan\1\flugdaten.csv")

print(daten)
mittelwert = daten['Auftrieb'].mean()
maxwert = daten['Auftrieb'].max()

print(f"Mittelwert Auftrieb: {mittelwert}")
print(f"Maximaler Auftrieb: {maxwert}")

plt.plot(daten['Geschwindigkeit'], daten['Auftrieb'], marker='o')
plt.title('Auftrieb vs. Geschwindigkeit')
plt.xlabel('Geschwindigkeit (km/h)')
plt.ylabel('Auftrieb (N)')
plt.grid(True)
plt.show()






