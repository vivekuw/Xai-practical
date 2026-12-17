import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = {"study_hours":[2,3,4,5,6,7,8,9,3,7,4,2],
        "Attendance":[50,55,60,65,70,75,80,85,45,90,70,40],
        "Previous_marks":[35,40,45,50,55,60,70,75,30,80,65,25],
        "Assignments":[2,3,4,5,6,7,8,9,1,10,6,1],
        "Result":['Fail','Fail','Fail','Pass','Pass','Pass','Pass','Pass','Fail','Pass','Pass','Fail']
        
        }

df = pd.DataFrame(data)

print(df)
