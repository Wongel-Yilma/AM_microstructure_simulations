import numpy as np
import matplotlib.pyplot as plt


### EBSD data points _- Extracted from the Bezier curve MC potts simulations papers  ####
##### X CUT POINTS #####
x1xa = np.array([608.5744643306687, 1291.549665014884, 3000.020227957304, 5314.840014580977, 8347.734492114154, 15706.464294715555, 30455.107073104075, 60857.44643306687, 121609.44886726083, 235802.83358869623, 471197.1059383582, 834773.4492114162, 1618640.2172048169, 3234475.9148768215, 9275135.468342338])
x2xa = np.array([1.0727969348659003, 1.379310344827586, 2.2988505747126435, 3.3716475095785436, 4.444444444444444, 7.509578544061302, 10.881226053639846, 11.64750957854406, 18.850574712643677, 17.01149425287356, 12.72030651340996, 3.5249042145593865, 5.517241379310344, 0, 0])


### Y Points ###
x1ya = np.array([562.341325190349, 1353.8761800225445, 2266.0169698035247, 5974.695679970707, 16737.25413919162, 32595.518570718323, 63479.219593504735, 123624.70354499415, 454877.79470037774, 941204.9672680671, 1725210.5499420392, 8858667.904100832])
x2ya = np.array([1.2307692307692308, 1.8461538461538463, 2.4615384615384617, 5.538461538461538, 9.692307692307693, 11.076923076923077, 9.692307692307693, 16.153846153846153, 10.461538461538462, 10.461538461538462, 0, 0])

#### Z points ####

x1za = np.array([608.5744643306687, 1291.549665014884, 2288.1111855414647, 4572.2578998898325, 8602.813795610196, 16186.402172048169, 32344.759148768215, 68643.79840439756, 121609.44886726083, 235802.83358869623, 443668.7330978616, 810021.8464148415, 1668100.537200059, 9850631.031294987])
x2za = np.array([1.839080459770115, 3.065134099616858, 3.9846743295019156, 6.590038314176245, 9.195402298850574, 13.946360153256704, 15.32567049808429, 13.486590038314175, 11.64750957854406, 13.18007662835249, 3.3716475095785436, 3.3716475095785436, 0, 0])



### Eccentricity Points X cut###

x1xe = np.array([0.2561728395061728, 0.48148148148148145, 0.5246913580246914, 0.5771604938271605, 0.6759259259259259, 0.7253086419753086, 0.7808641975308641, 0.8765432098765431, 0.978395061728395, 1])
x2xe = np.array([-0.19230769230769232, 0, 2.307692307692308, 0, 0, 6.923076923076923, 4.038461538461538, 10.961538461538462, 37.30769230769231, 0])


### Eccentricity Points Y cut###

x1ye = np.array([0.23384615384615384, 0.3261538461538461, 0.37538461538461537, 0.47692307692307695, 0.5230769230769231, 0.5723076923076923, 0.6276923076923077, 0.676923076923077, 0.7261538461538461, 0.7723076923076924, 0.8276923076923077, 0.8738461538461538, 0.9784615384615385, 1])
x2ye = np.array([0.3861003861003861, -0.19305019305019305, 1.1583011583011582, 0.3861003861003861, 1.9305019305019306, 6.177606177606178, 2.3166023166023164, 5.405405405405405, 6.563706563706564, 4.633204633204633, 10.038610038610038, 9.845559845559846, 31.46718146718147, 0])

### Eccentricity Points Z cut###

x1ze = np.array([0.2523076923076923, 0.4584615384615385, 0.5015384615384615, 0.5815384615384616, 0.676923076923077, 0.7292307692307692, 0.7784615384615384, 0.8246153846153846, 0.8738461538461538, 0.9230769230769231, 1])
x2ze = np.array([0, 0.3861003861003861, 0.5791505791505791, 2.3166023166023164, 6.94980694980695, 6.177606177606178, 7.915057915057915, 11.003861003861005, 19.69111969111969, 23.745173745173744, 0])

data_xa = np.load("./Datasets/plot_x1_areas.npy")
data_xe = np.load("./Datasets/plot_x1_ecc.npy")

data_ya = np.load("./Datasets/plot_y1_areas.npy")
data_ye = np.load("./Datasets/plot_y1_ecc.npy")

data_za = np.load("./Datasets/plot_z1_areas.npy")
data_ze = np.load("./Datasets/plot_z1_ecc.npy")


bins_xa = data_xa[:,0]
areas_xa = data_xa[:,1]
bins_xe = data_xe[:,0]
ecc_xe = data_xe[:,1]


bins_ya = data_ya[:,0]
areas_ya = data_ya[:,1]
bins_ye = data_ye[:,0]
ecc_ye = data_ye[:,1]


bins_za = data_za[:,0]
areas_za = data_za[:,1]
bins_ze = data_ze[:,0]
ecc_ze = data_ze[:,1]


fig,ax = plt.subplots(2,3,figsize=(18,13),gridspec_kw={'wspace': 0.3, 'hspace': 0.25})


plt.rcParams.update({'font.size': 14})

ax[0,0].plot(x1xa, x2xa, marker='o',color='cornflowerblue')
ax[0,0].plot(bins_xa, areas_xa*100, marker='*', color='crimson')
ax
ax[0,0].set_xscale('log')
ax[0,0].set_title('X cut --Area')
ax[0,0].set_ylabel('Area Percentage (%)',fontsize=14)
ax[0,0].set_xlabel(r'Grain Area ($\mu m^2$)',fontsize=14)




ax[0,1].plot(x1ya, x2ya, marker='o',color='cornflowerblue')
ax[0,1].plot(bins_ya, areas_ya*100, marker='*',color='crimson')

ax[0,1].set_xscale('log')
ax[0,1].set_title('Y cut --Area')
ax[0,1].set_ylabel('Area Percentage (%)',fontsize=14)
ax[0,1].set_xlabel(r'Grain Area ($\mu m^2$)',fontsize=14)


ax[0,2].plot(x1za, x2za, marker='o',color='cornflowerblue')
ax[0,2].plot(bins_za, areas_za*100, marker='*', color='crimson')

ax[0,2].set_xscale('log')
ax[0,2].set_title('Z cut --Area')

ax[0,2].set_ylabel('Area Percentage (%)',fontsize=14)
ax[0,2].set_xlabel(r'Grain Area ($\mu m^2$)',fontsize=14)


ax[1,0].plot(x1xe, x2xe, marker='o',color='cornflowerblue')
ax[1,0].plot(bins_xe, ecc_xe*100, marker='o',color='crimson')

ax[1,0].set_title('X cut--Eccentricity')
ax[1,0].set_ylabel('Area Percentage (%)',fontsize=14)
ax[1,0].set_xlabel('Eccentricity ',fontsize=14)


ax[1,1].plot(x1ye, x2ye, marker='o',color='cornflowerblue')
ax[1,1].plot(bins_ye, ecc_ye*100, marker='o',color='crimson')

ax[1,1].set_title('Y cut--Eccentricity')
ax[1,1].set_ylabel('Area Percentage (%)',fontsize=14)
ax[1,1].set_xlabel('Eccentricity ',fontsize=14)



ax[1,2].plot(x1ze, x2ze, marker='o',color='cornflowerblue')
ax[1,2].plot(bins_ze, ecc_ze*100, marker='o',color='crimson')

ax[1,2].set_title('Z cut--Eccentricity')
ax[1,2].set_ylabel('Area Percentage (%)',fontsize=14)
ax[1,2].set_xlabel('Eccentricity ',fontsize=14)

plt.savefig("./validation_plots.png", dpi=500)

plt.show()
