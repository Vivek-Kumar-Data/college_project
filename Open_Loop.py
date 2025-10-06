from bsm2_python import BSM2OL
import time
import csv

start_time = time.time()
# initialise the BSM2 Open Loop model
bsm2_ol = BSM2OL(data_out='data/open_loop.csv',evaltime=[127,129],endtime=140)

# run the simulation
bsm2_ol.simulate()
end_time = time.time()

print(end_time-start_time)

effluent_data = bsm2_ol.y_eff_all

influent_data = bsm2_ol.y_in_all

with open("open_effluent.csv", 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(effluent_data)

with open("open_influent.csv", 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(influent_data)