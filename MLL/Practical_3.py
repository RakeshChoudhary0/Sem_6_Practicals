# DATE : 28 NOV PRACICAL NO 3

import numpy as np

def findAngle():
    a = input("Enter Vector a:").strip().split()
    b= input("Enter Vector b:").strip().split()
    x = np.array([float(x) for x in a])
    y= np.array([float(x) for x in b])

    if x.shape != y.shape:
        print("The shape of the vectors are not same.")
        return
    
    dot_product = np.dot(x,y)
    mag_x = np.linalg.norm(x)
    mag_y = np.linalg.norm(y)
    # finding The angle


    if mag_x == 0 or mag_y == 0 :
        print("Error , Magnitute must be ZERO")
        return

    cos_theta = dot_product /( mag_x * mag_y )
    cos_theta =np.clip(cos_theta , -1.0 , 1.0)
  

    theta_inRAD = np.arccos(cos_theta)
    theta_inDEG = np.degrees(theta_inRAD)
    
    print(f"The angle B/w the Vector {x} and {y} in Rad and Deg is Respectively : {theta_inRAD} , {theta_inDEG}")

findAngle()
