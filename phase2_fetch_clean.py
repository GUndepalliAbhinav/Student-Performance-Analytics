import pandas as pd
from sqlalchemy import create_engine
import numpy as np

engine=create_engine('mysql+mysqlconnector://root:abhinav%40123@localhost/student_project')
df=pd.read_sql('select * from students',engine)
print('Student Data:')
print(df)
print('\nshape:',df.shape)
print('\ncolumns:',df.columns)
print('Missing Values:',df.isnull().sum())
print('no.of duplicated rows:',df.duplicated().sum())
df['Performance']=np.where(df['marks']>85,'Excellent' ,np.where(df['marks']<70,'Needs Improvement','Good'))
print('Performance category added:\n',df)
df['attendance_status']=np.where(df['attendance']>=85,'High',np.where(df['attendance']<70,'Low','Medium'))
print('Attendance status added:\n',df)
df.to_sql('students',con=engine,if_exists='replace',index=False)
df.to_excel('students_cleaned.xlsx',index=False)