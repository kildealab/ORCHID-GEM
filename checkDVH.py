import pydicom as dcm
import numpy as np
import pandas as pd
import os
from matplotlib import pyplot as plt
import json
import gc
import time
import sys
sys.path.append('../utils')
import radiomics_utils
from radiomics_utils import *

import dicom_utils
from dicom_utils import *
import mcode_utils
from mcode_utils import *

def check_DVH_Sequence(RD_file_path):
    try:
        ds = dcm.dcmread(RD_file_path)
        dose = ds.DVHSequence
        return True
    except:
        return False


path_patients = '/mnt/iDriveShare/Kayla/CBCT_images/kayla_extracted/'
path_save   = 'output_example'
dicoPATH = True
patients_to_sort = sorted([f for f in os.listdir(path_patients)])

    
with open("PatientwDVH.txt", "w") as file:
    with open("Patient_WoDVH.txt", "w") as file2:
        for path in patients_to_sort:
            print("          Processing patient: "+path+"       ")
            path_patient = path_patients+path

            paths_images_all = get_all_folder_images(path_patient)
    
            paths_RT = get_dirs_RT(paths_images_all,dicoPATH)
            paths_RD = get_dirs_RD(paths_RT,paths_images_all,dicoPATH)

            for key in paths_RT.items():
                RS_file_path = paths_RT[key[0]]
                RS_file_path_2 = ("/").join(RS_file_path.split('/')[:-1])
                keys_RD = [key_RD[0] for key_RD in paths_RD.items()]
                if RS_file_path_2 in keys_RD:
                    RD_file_path = paths_RD[RS_file_path_2]
                    gc.collect()
                    returnn = check_DVH_Sequence(RD_file_path)

                    if returnn==True:
                
                        file.write(path)
                        file.write('\n')
                
                    else:
                    
                        file2.write(path)
                        file2.write('\n')
    
        gc.collect()

