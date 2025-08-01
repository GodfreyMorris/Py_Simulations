import os
import os.path
from os import path
import openpyxl 
from openpyxl import workbook
os.chdir(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2")

wb = openpyxl.Workbook()    #Create master excel file to save all data
ws = wb.active


list_of_headings=['BELT1_RMS_ERROR','BELT1_MEAN','BELT1_CROWN_RMS_ERROR','BELT1_CROWN_MEAN','BELT1_SHOULDER_RMS_ERROR','BELT1_SHOULDER_MEAN','SIDEWALL_RMS_ERROR','SIDEWALL_MEAN','SIDEWALL_SET_RMS_ERROR','SIDEWALL_SET_MEAN','PLY1_MEAN','PLY2_MEAN']
for j in range(12):
    ws.cell(row=1,column=j+2).value=list_of_headings[j]


for i in range(0,1875):
  #Change working directory to find odb file
  f = open("ODB_SCRIPT.py", "r")
  filedata = f.read().replace('folder_'+str(i), 'folder_'+str(i+1))
  f.close()  
  f = open("ODB_SCRIPT.py", 'w')
  f.write(filedata)
  f.close() 
  os.system(r'start /wait cmd /c "abaqus cae noGUI='+str(r'G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ODB_SCRIPT.py')+'"')
  
  f_exists=str(path.exists(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_"+str(i+1)+"\RESULT.TXT"))

  if str(True)==f_exists:
    #Read result file
    f = open(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_"+str(i+1)+"\RESULT.TXT", 'r')
    RESULT_FILE=f.readlines()
    BELT1_RMS_ERROR=RESULT_FILE[0]
    BELT1_MEAN=RESULT_FILE[1]
    BELT1_CROWN_RMS_ERROR=RESULT_FILE[2]
    BELT1_CROWN_MEAN=RESULT_FILE[3]
    BELT1_SHOULDER_RMS_ERROR=RESULT_FILE[4]
    BELT1_SHOULDER_MEAN=RESULT_FILE[5]
    SIDEWALL_RMS_ERROR=RESULT_FILE[6]
    SIDEWALL_MEAN=RESULT_FILE[7]
    SIDEWALL_SET_RMS_ERROR=RESULT_FILE[8]
    SIDEWALL_SET_MEAN=RESULT_FILE[9]
    PLY1_MEAN=RESULT_FILE[10]
    PLY2_MEAN=RESULT_FILE[11]
    folder_no=i+1
    outputs=[folder_no,BELT1_RMS_ERROR,BELT1_MEAN,BELT1_CROWN_RMS_ERROR,BELT1_CROWN_MEAN,BELT1_SHOULDER_RMS_ERROR,BELT1_SHOULDER_MEAN,SIDEWALL_RMS_ERROR,SIDEWALL_MEAN,SIDEWALL_SET_RMS_ERROR,SIDEWALL_SET_MEAN,PLY1_MEAN,PLY2_MEAN]
    ws.append(outputs)     
  wb.save(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ODB_RESULT.xlsx") 