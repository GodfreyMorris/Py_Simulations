import matplotlib.pyplot as plt
import numpy as np
import itertools 
from scipy import interpolate
import os.path
from os import path
import matplotlib.pyplot as plt


#Base coordinates of ply1.
x_base1=[304.9674, 302.6619, 295.7768, 285.2806, 271.6389, 257.3113, 245.1021, 236.9022, 223.4054]
x_base=x_base1[0:9]
#print(x_base)
y_base1=[0.00, -20.6002, -40.1564, -58.046, -73.67, -77.8622, -69.2722, -56.3545, -49.2402]
y_base=y_base1[0:9]
#print(y_base)

nodes1=tuple(zip(x_base1, y_base1))
Tail_list=nodes1[9:9]
#print(nodes1)
#Base coordinates are used as x,y.
x=x_base
y=y_base

nodes=tuple(zip(x, y))
#print(nodes)

#Radius and Centre of given base points.
radius=[]
centre_x=[]
centre_y=[]
for i in range(len(x)-2):
    c = (x[i]-x[i+1])**2 + (y[i]-y[i+1])**2
    a = (x[i+1]-x[i+2])**2 + (y[i+1]-y[i+2])**2
    b = (x[i+2]-x[i])**2 + (y[i+2]-y[i])**2
    s = 2*(a*b + b*c + c*a) - (a*a + b*b + c*c) 
    centre_x.append((a*(b+c-a)*x[i] + b*(c+a-b)*x[i+1] + c*(a+b-c)*x[i+2]) / s)
    centre_y.append((a*(b+c-a)*y[i] + b*(c+a-b)*y[i+1] + c*(a+b-c)*y[i+2]) / s )
    ar = a**0.5
    br = b**0.5
    cr = c**0.5 
    radius.append(ar*br*cr / ((ar+br+cr)*(-ar+br+cr)*(ar-br+cr)*(ar+br-cr))**0.5)

centre=tuple(zip(centre_x, centre_y))

#Repeat radius and centre points in starting and ending. 
radius.insert(0, radius[0])
radius.insert(len(radius), radius[-1])
#print("Radius=",radius)

centre=list(np.array(centre))
centre.insert(0, centre[0])
centre.insert(len(centre), centre[-1])
#print("centre=",centre)

#Offset points from original coordinates.
x_disp=[]
y_disp=[]
displacement=[-1,-0.5,0,0.5,1]
for j in range(len(nodes)):
    for n in displacement:
        m=radius[j]+n
        x2=nodes[j][0]
        x1=centre[j][0]
        y2=nodes[j][1]
        y1=centre[j][1]
        x_disp.append((m*x2-n*x1)/(m-n))
        y_disp.append((m*y2-n*y1)/(m-n))
      
#plt.plot(x,y,'r')
#plt.scatter(x,y)
#plt.scatter(x_disp,y_disp)
#plt.show()
nodes_new=tuple(zip(x_disp, y_disp))
print(nodes_new)

#Create general list having sublist(offset nodes coordinates) for every nodes. 
n=len(displacement)
nodes_disp= [nodes_new[i * n:(i + 1) * n] for i in range((len(nodes_new) + n - 1) // n )] 
#print(nodes_disp)
#Manual changing of points offsetting distances
nodes_disp=[((303.96740213784176, -0.00206777152172681), (304.4674010689209, -0.001033885760863405), (304.9674, 0.0), (305.4673989310791, 0.001033885760863405), (305.96739786215824, 0.00206777152172681),),((301.6870998670902, -20.37711996754735), (302.17449993354506, -20.488659983773676), (302.6619, -20.6002), (303.1493000664549, -20.711740016226326), (303.6367001329098, -20.82328003245265),),((294.86973481160413, -39.735409805339586), (295.323267405802, -39.94590490266979), (295.7768, -40.1564), (296.23033259419793, -40.36689509733021), (296.6838651883959, -40.57739019466041),),((284.46915892614845, -57.46156575761963), (284.87487946307425, -57.75378287880982), (285.2806, -58.046), (285.68632053692573, -58.33821712119018), (286.09204107385153, -58.63043424238037),),((271.389907692952, -73.2364070675957), (271.6389, -73.67), (271.8878923070479, -74.10359293240431),),((257.3113, -77.8622),),((245.1021, -69.2722),),((236.9022, -56.3545),),((223.4054, -49.2402),)]
#print((len(nodes_disp)))                                                                                                                                                                                                      

#Manually modified x_disp, y_disp
x_disp1=[303.96740213784176, 304.4674010689209, 304.9674, 305.4673989310791, 305.96739786215824, 301.6870998670902, 302.17449993354506, 302.6619, 303.1493000664549, 303.6367001329098, 294.86973481160413, 295.323267405802, 295.7768, 296.23033259419793, 296.6838651883959, 284.46915892614845, 284.87487946307425, 285.2806, 285.68632053692573, 286.09204107385153, 271.389907692952, 271.6389, 271.8878923070479, 257.3113, 245.1021, 236.9022, 223.4054]
y_disp1=[-0.00206777152172681, -0.001033885760863405, 0.0, 0.001033885760863405, 0.00206777152172681, -20.37711996754735, -20.488659983773676, -20.6002, -20.711740016226326, -20.82328003245265, -39.735409805339586, -39.94590490266979, -40.1564, -40.36689509733021, -40.57739019466041, -57.46156575761963, -57.75378287880982, -58.046, -58.33821712119018, -58.63043424238037, -73.2364070675957, -73.67, -74.10359293240431, -77.8622, -69.2722, -56.3545, -49.2402]
#Permutation of all possible profiles.
permuted_list = list(itertools.product(*nodes_disp)) 
print(len(permuted_list))
#print(permuted_list[0][0][0])

#First constraint establishing nodes has to be arranged in descending order along x axis direction.
selected_permuted_list_1=[]
for k in range(len(permuted_list)):
    l=0
    while l < len(permuted_list[0])-1: 
        if(permuted_list[k][l+1][0] > permuted_list[k][l][0]): 
            break
        l += 1
    if (l==len(permuted_list[0])-1) : 
        selected_permuted_list_1.append(permuted_list[k])
print(len(selected_permuted_list_1))
"""
#second constraint establishing nodes has to be arranged in descending order along y axis direction upto lowest point.
selected_permuted_list_2=[]
for m in range(len(selected_permuted_list_1)):
    n=0
    while n < 4: #lowest point position
        if(selected_permuted_list_1[m][n+1][1] > selected_permuted_list_1[m][n][1]): 
            break
        n += 1
    if (n==4): 
        selected_permuted_list_2.append(selected_permuted_list_1[m])
print(len(selected_permuted_list_2))

#Third constraint establishing nodes has to be arranged in ascending order along y axis direction from lowest point.
selected_permuted_list_3=[]
for o in range(len(selected_permuted_list_2)):
    p=4
    while p < 6: #lowest point position
        if(selected_permuted_list_2[o][p+1][1] < selected_permuted_list_2[o][p][1]): 
            break
        p += 1
    if (p==6): 
        selected_permuted_list_3.append(selected_permuted_list_2[o])
print(len(selected_permuted_list_3))
"""
ALL_PROFILE_LIST=[]
#plot values from general list
for o in range(len(selected_permuted_list_1)):
    list1=selected_permuted_list_1[o]
    list1=list1+Tail_list
    #print(list1)
    x = [x[0] for x in list1]
    y = [x[1] for x in list1]
    ALL_PROFILE_LIST.append(tuple(zip(x,y)))
    tck,u     = interpolate.splprep( [x,y] ,s = 0 )
    x_new,y_new = interpolate.splev( np.linspace( 0, 1, 100 ), tck,der = 0)
    plt.plot(x_new,y_new,'k')
"""
    tck,u = interpolate.splprep( [x_base1,y_base1] ,s = 0 )
    x_base,y_base = interpolate.splev( np.linspace( 0, 1, 100 ), tck,der = 0)
    plt.plot(x_base,y_base,'r')
    plt.scatter(x_disp1,y_disp1)
    x_tail = [x[0] for x in Tail_list]
    y_tail = [x[1] for x in Tail_list]   
    plt.scatter(x_tail,y_tail)
    plt.legend( [ 'data' , 'spline'] )
    plt.rcParams["figure.figsize"] = (15,15)
    plt.xlim(200, 310)
    plt.ylim(-75, 0)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()
###############ALL_PROFILE_LIST is obtained & script to run the abaqus scripts
"""
import os
os.chdir(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2")  
import openpyxl 
from openpyxl import workbook
#from openpyxl.utils import get_column_letter
#from openpyxl.styles import Alignment,Font,PatternFill
#from openpyxl.styles.borders import Border, Side


#create folders
root_path = r'G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\All_Folders'

for i in range(1386,1875):
  os.mkdir(os.path.join(root_path,'folder_'+str(i+1)))
  #Change working directory for writing input files
  f = open("FULL_AXI_PREPARATION.py", "r")
  filedata = f.read().replace('folder_'+str(i), 'folder_'+str(i+1))
  f.close()  
  f = open("FULL_AXI_PREPARATION.py", 'w')
  f.write(filedata)
  f.close()  
  #Replacing ply1 points
  f = open("FULL_AXI_PREPARATION.py", "r")
  new_line=f.readlines()
  #print(len(new_line))
  new_line.pop(20)
  #print(new_line[20])
  new_line.insert(20,"ply1_points="+str(ALL_PROFILE_LIST[i])+str("\n"))
  f.close()  
  #print(len(new_line))
  f = open("FULL_AXI_PREPARATION.py", "w")
  #print(len(file.read()))
  for j in range(len(new_line)):
    f.write(new_line[j])
  f.close()  
  os.system(r'start /wait cmd /c "abaqus cae noGUI='+str(r'G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\FULL_AXI_PREPARATION.py')+'"')