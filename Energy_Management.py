from bsm2_python import BSM2OLEM
import numpy as np
import csv
# evaltime=np.array([127,129]),
bsm2_olem = BSM2OLEM(data_out = 'data/energy_management_day.csv',evaltime=np.array([127,129]),endtime=130)

bsm2_olem.simulate()

print(bsm2_olem.boilers_heat_all)

# get the cumulated cash flow of the plant
cash_flow = bsm2_olem.economics.cum_cash_flow

energy_effluent = bsm2_olem.y_eff_all

with open("energy_effluent.csv", 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(energy_effluent)