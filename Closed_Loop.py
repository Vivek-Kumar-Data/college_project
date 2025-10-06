from bsm2_python import BSM2CL
from tqdm import tqdm

bsm2_cl = BSM2CL(data_out='data/closed_loop.csv')

# The custom DO setpoint for the BSM2 default aeration control
so4_ref = 1.5

for idx, _ in enumerate(tqdm(bsm2_cl.simtime)):
    bsm2_cl.step(idx, so4_ref)

# get the final performance of the plant
oci = bsm2_cl.get_final_performance()

print(oci)
