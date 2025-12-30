import pandas as pd
from sqlalchemy import create_engine
engine=create_engine('mysql+mysqlconnector://root:abhinav%40123@localhost/student_project')
df=pd.read_sql('select * from students',engine)
print('Student Data:')
print(df)
print('Average Marks:',df['marks'].mean())
top_performer=df.iloc[df['marks'].idxmax()]
print('\nTop Performer:\n',top_performer[['name','marks','city','attendance']])
least_performer=df.iloc[df['marks'].idxmin()]
print('\nleast performer:\n',least_performer[['name','marks','city','attendance']])
print('\nCity with best Average marks:',df.groupby('city')['marks'].mean().idxmax())
print('\nNo of students from each city:\n',df.groupby('city')['marks'].count())
Performance_count=df.groupby('Performance')['marks'].count()
print('\nPerformance Category Counts:\n',Performance_count)
Performance_percentage=Performance_count/len(df)*100
print('\nPerformance Percentage:\n',Performance_percentage)
print('\nRelation btw attandance and marks:\n',df.groupby('attendance_status')['marks'].mean())
print('\nStudents needed help are:\n',df[(df['marks']<65) | (df['attendance']<70)][['name','marks','attendance','city']])
print('\nStrong Student:\n',df[(df['marks']>=85) & (df['attendance']>=85)][['name','marks','attendance','city']])
print('\nCONCLUSION:\n')
print('Average Marks:',df['marks'].mean())
print('Best Performing City=',df.groupby('city')['marks'].mean().idxmax())
print(Performance_percentage['Needs Improvement'],'% students need improvement')
print('Attendance clearly effects marks')