import numpy as np
from bsm2_python import BSM2OL
from tqdm import tqdm
import csv

bsm2_ol = BSM2OL(data_out='data/aeration.csv')

# The kla values to choose from
select_klas = np.array([0, 60, 120, 180, 240])

for idx, _ in enumerate(tqdm(bsm2_ol.simtime)):
    # select random klas for all five ASM1 reactors
    klas = np.random.choice(select_klas, 5)

    # make a step in the simulation with the specified kla values
    bsm2_ol.step(idx, klas)


oci = bsm2_ol.get_final_performance()

bsm2_ol.simulate()

energy_effluent = bsm2_ol.y_eff

with open("custom_aeration.csv", 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(energy_effluent)