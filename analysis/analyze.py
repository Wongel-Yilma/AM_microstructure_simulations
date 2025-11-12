import numpy as np
from helper_functions import fit_ellipse, fit_ellipse_pca
with open('./base/Datasets/base_y1.dump', 'r') as file:
    data = file.readlines()
data = data[9:]  # Skip the first 9 header lines
print(len(data))
data_np = np.zeros((len(data), 6))
for i in range(len(data)):
    data_np[i] = [float(k) for k in data[i].split()]
unique_ids = np.unique(data_np[:, 1].astype(int))


import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

ecc =[ ]
areas = []
angles = []

for k in range(len(unique_ids)):
    uid = unique_ids[k]
    positions = data_np[data_np[:, 1] == uid][:,2:5]
    positions = np.delete(positions, 1, axis=1)  # Remove z-axis for 2D ellipse fitting
    # try:
    (x0, y0), a_axis, b_axis,theta, eccentricity, pts = fit_ellipse_pca(positions)
    if eccentricity < 0 or eccentricity > 0.995:
        # print("Remove this data point")
        continue
    elif np.isnan(eccentricity):
        print("Remove this data point")
        continue
    if theta < 0:
        theta += np.pi

    ecc.append(eccentricity)
    areas.append(positions.shape[0])
    angles.append(theta)
    # print(eccentricity, theta)
    # fig, ax = plt.subplots()
    # ax.scatter(pts[:,0], pts[:,1], s=30)
    # ellipse = Ellipse((x0, y0), 2*a_axis, 2*b_axis, angle=np.degrees(theta),
    #                 edgecolor='red', facecolor='none', lw=2)
    # ax.add_patch(ellipse)
    # ax.set_aspect('equal')
    # plt.show()
    # except:
    #     print(f"Could not fit ellipse for ID {uid}")

print(len(ecc), len(unique_ids))
data_set = np.array([areas, ecc, angles]).T
np.save("./base/Datasets/base_y1.npy", data_set)

