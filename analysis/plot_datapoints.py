import numpy as np

data =  np.load("./base/Datasets/base_z1.npy")
print(data.shape)
sorting_indices = np.argsort(data[:,0])
data = data[sorting_indices]
areas = data[:,0]*100
eccentricities = data[:,1]

# bins = np.logspace(np.log10(areas.min()), np.log10(areas.max()), num=30)
bins = np.logspace(3, 7, num=25)
areas_total = []
# areas_count = []
for i in range(len(bins)):
    filter_indices = np.where((areas >= bins[i-1]) & (areas < bins[i]))[0]
    areas_total.append(np.sum(areas[filter_indices]))
    # areas_count.append(len(filter_indices))

    # areas_total.append(len(filter_indices))
# areas_count = np.array(areas_count)/np.sum(areas_count)
areas_total = np.array(areas_total)/np.sum(areas)


# exit()
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8,6))
plt.plot(bins, areas_total)
# plt.plot(bins, areas_count, color='orange')

plt.xscale('log')
plt.ylim(0,0.4)
plt.show()
np.save( "./base/Datasets/plot_z1_areas.npy",np.hstack((bins.reshape(-1,1), areas_total.reshape(-1,1))))

bins_e = np.linspace(0, 1, num=25)
eccentricities_total = []
for i in range(len(bins_e)):
    filter_indices = np.where((eccentricities >= bins_e[i-1]) & (eccentricities < bins_e[i]))[0]
    eccentricities_total.append(np.sum(areas[filter_indices]))

eccentricities_total = np.array(eccentricities_total)/np.sum(eccentricities_total)
fig, ax = plt.subplots(figsize=(8,6))
plt.plot(bins_e, eccentricities_total)
# plt.plot(bins, areas_count, color='orange')

# plt.xscale('log')
# plt.ylim(0,0.4)
plt.show()
np.save( "./base/Datasets/plot_z1_ecc.npy",np.hstack((bins_e.reshape(-1,1), eccentricities_total.reshape(-1,1))))
