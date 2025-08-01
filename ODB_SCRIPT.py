from odbAccess import openOdb
location=r'G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\axi.odb'
odb = openOdb(path=location)



#############################################################################################belt_1 RMSE script
belt1_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_BELT_1']
belt1_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_BELT_1'].elements)

#max principle list
belt1_elements_maxprinciple_list=[]
for i in range(belt1_elements_len):
	belt1_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=belt1_elements).values[i].maxPrincipal)

#To convert meter to mm and remove top portion of belt
#belt_elements_maxprinciple_list=[i/1000000 for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=[round(i,2) for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=list(set(belt_elements_maxprinciple_list))

#RMSE
belt1_mean=sum(belt1_elements_maxprinciple_list)/len(belt1_elements_maxprinciple_list)
square_list=[]
for m in range(len(belt1_elements_maxprinciple_list)):
	square_list.append((belt1_elements_maxprinciple_list[m]-belt1_mean)**2)
BELT1_RMS_ERROR=(sum(square_list)/len(belt1_elements_maxprinciple_list))**0.5
BELT1_MEAN=belt1_mean
#result
#print(BELT1_RMS_ERROR)

#############################################################################################belt_1 CROWN
belt1_crown_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_CROWN_ELEMENTS']
belt1_crown_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_CROWN_ELEMENTS'].elements)

#max principle list
belt1_crown_elements_maxprinciple_list=[]
for i in range(belt1_crown_elements_len):
	belt1_crown_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=belt1_crown_elements).values[i].maxPrincipal)

#To convert meter to mm and remove top portion of belt
#belt_elements_maxprinciple_list=[i/1000000 for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=[round(i,2) for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=list(set(belt_elements_maxprinciple_list))

#RMSE
belt1_crown_mean=sum(belt1_crown_elements_maxprinciple_list)/len(belt1_crown_elements_maxprinciple_list)
square_list=[]
for m in range(len(belt1_crown_elements_maxprinciple_list)):
	square_list.append((belt1_crown_elements_maxprinciple_list[m]-belt1_mean)**2)
BELT1_CROWN_RMS_ERROR=(sum(square_list)/len(belt1_crown_elements_maxprinciple_list))**0.5
BELT1_CROWN_MEAN=belt1_crown_mean
#result
#print(BELT1_RMS_ERROR)

#############################################################################################belt_1 shoulder
belt1_shoulder_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_SHOULDER_ELEMENTS']
belt1_shoulder_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['BELT_1_SHOULDER_ELEMENTS'].elements)

#max principle list
belt1_shoulder_elements_maxprinciple_list=[]
for i in range(belt1_shoulder_elements_len):
	belt1_shoulder_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=belt1_shoulder_elements).values[i].maxPrincipal)

#To convert meter to mm and remove top portion of belt
#belt_elements_maxprinciple_list=[i/1000000 for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=[round(i,2) for i in belt_elements_maxprinciple_list]
#belt_elements_maxprinciple_list=list(set(belt_elements_maxprinciple_list))

#RMSE
belt1_shoulder_mean=sum(belt1_shoulder_elements_maxprinciple_list)/len(belt1_shoulder_elements_maxprinciple_list)
square_list=[]
for m in range(len(belt1_shoulder_elements_maxprinciple_list)):
	square_list.append((belt1_shoulder_elements_maxprinciple_list[m]-belt1_mean)**2)
BELT1_SHOULDER_RMS_ERROR=(sum(square_list)/len(belt1_shoulder_elements_maxprinciple_list))**0.5
BELT1_SHOULDER_MEAN=belt1_shoulder_mean
#result
#print(BELT1_RMS_ERROR)

#############################################################################################################################sidewall RMSE script
sidewall_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['SIDEWALL_ELEMENTS']
sidewall_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['SIDEWALL_ELEMENTS'].elements)

#max principle list
sidewall_elements_maxprinciple_list=[]
for i in range(sidewall_elements_len):
	sidewall_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=sidewall_elements).values[i].maxPrincipal)

#RMSE
sidewall_mean=sum(sidewall_elements_maxprinciple_list)/len(sidewall_elements_maxprinciple_list)
square_list=[]
for m in range(len(sidewall_elements_maxprinciple_list)):
	square_list.append((sidewall_elements_maxprinciple_list[m]-sidewall_mean)**2)
SIDEWALL_RMS_ERROR=(sum(square_list)/len(sidewall_elements_maxprinciple_list))**0.5
SIDEWALL_MEAN=sidewall_mean

#result
#print(SIDEWALL_RMS_ERROR)
#print(SIDEWALL_MEAN)
#############################################################################################################################sidewall set RMSE script
sidewall_elements_set=odb.rootAssembly.instances['PART-1-1'].elementSets['SIDEWALL_ELEMENTS_SET']
sidewall_elements_set_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['SIDEWALL_ELEMENTS_SET'].elements)

#max principle list
sidewall_elements_set_maxprinciple_list=[]
for i in range(sidewall_elements_set_len):
	sidewall_elements_set_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=sidewall_elements_set).values[i].maxPrincipal)

#RMSE
sidewall_set_mean=sum(sidewall_elements_set_maxprinciple_list)/len(sidewall_elements_set_maxprinciple_list)
square_list=[]
for m in range(len(sidewall_elements_set_maxprinciple_list)):
	square_list.append((sidewall_elements_set_maxprinciple_list[m]-sidewall_set_mean)**2)
SIDEWALL_SET_RMS_ERROR=(sum(square_list)/len(sidewall_elements_set_maxprinciple_list))**0.5
SIDEWALL_SET_MEAN=sidewall_set_mean

#result
#print(SIDEWALL_SET_RMS_ERROR)
#print(SIDEWALL_SET_MEAN)
########################################################################################################################
ply1_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['PLY1_PLY1']
ply1_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['PLY1_PLY1'].elements)

#max principle list
ply1_elements_maxprinciple_list=[]
for i in range(ply1_elements_len):
	ply1_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=ply1_elements).values[i].maxPrincipal)

#RMSE
ply1_mean=sum(ply1_elements_maxprinciple_list)/len(ply1_elements_maxprinciple_list)
PLY1_MEAN=ply1_mean

#result
#print(PLY1_MEAN)
########################################################################################################################
ply2_elements=odb.rootAssembly.instances['PART-1-1'].elementSets['PLY2_PLY2']
ply2_elements_len=len(odb.rootAssembly.instances['PART-1-1'].elementSets['PLY2_PLY2'].elements)

#max principle list
ply2_elements_maxprinciple_list=[]
for i in range(ply2_elements_len):
	ply2_elements_maxprinciple_list.append(odb.steps['INFLATION'].frames[-1].fieldOutputs['S'].getSubset(region=ply2_elements).values[i].maxPrincipal)

#RMSE
ply2_mean=sum(ply2_elements_maxprinciple_list)/len(ply2_elements_maxprinciple_list)
PLY2_MEAN=ply2_mean

#result
#print(PLY2_MEAN)
#######################################################################################################################
#save data in new txt file
result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'w')
result_txt.write(str(BELT1_RMS_ERROR))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(BELT1_MEAN))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(BELT1_CROWN_RMS_ERROR))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(BELT1_CROWN_MEAN))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(BELT1_SHOULDER_RMS_ERROR))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(BELT1_SHOULDER_MEAN))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(SIDEWALL_RMS_ERROR))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(SIDEWALL_MEAN))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(SIDEWALL_SET_RMS_ERROR))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(SIDEWALL_SET_MEAN))
result_txt.close()

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(PLY1_MEAN))

result_txt = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0\RESULT.TXT", 'a')
result_txt.write("\n"+str(PLY2_MEAN))
result_txt.close()
