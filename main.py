import numpy as np
import skfuzzy as fuzzy
from skfuzzy import control as ctrl


suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')


suhu['dingin'] = fuzzy.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzzy.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzzy.trimf(suhu.universe, [30, 40, 40])

kelembapan['rendah'] = fuzzy.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['sedang'] = fuzzy.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['tinggi'] = fuzzy.trimf(kelembapan.universe, [60, 100, 100])

kecepatan['lambat'] = fuzzy.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzzy.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzzy.trimf(kecepatan.universe, [60, 100, 100])

rule1 = ctrl.Rule(suhu['dingin'] | kelembapan['rendah'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['normal'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] & kelembapan['tinggi'], kecepatan['cepat'])


fan_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
fan_simulation = ctrl.ControlSystemSimulation(fan_ctrl)


fan_simulation.input['suhu'] = 32
fan_simulation.input['kelembapan'] = 85


fan_simulation.compute()

print(f"Hasil Kecepatan Kipas: {fan_simulation.output['kecepatan']:.2f}%")


suhu.view()
kecepatan.view(sim=fan_simulation)