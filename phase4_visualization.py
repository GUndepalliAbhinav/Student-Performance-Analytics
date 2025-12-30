import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sqlalchemy import create_engine
engine=create_engine('mysql+mysqlconnector://root:abhinav%40123@localhost/student_project')
df=pd.read_sql('select * from students',engine)
print(df)


city_avg_marks=df.groupby('city')['marks'].mean()
plt.figure(figsize=(6,4))
plt.bar(city_avg_marks.index,city_avg_marks.values,color='skyblue',edgecolor='black')
plt.xlabel('City')
plt.ylabel('Average Marks')
plt.title('Average Marks vs City')
plt.grid(axis='y',linestyle='--',alpha=0.6)
plt.savefig("city_avg_marks.png", dpi=300)
plt.show()


plt.figure(figsize=(6,4))
plt.hist(df['marks'],bins=5,edgecolor='black')
plt.xlabel('marks')
plt.ylabel('count')
plt.title('Marks Distribution')
plt.grid(axis='y',linestyle='--',alpha=0.6)
plt.savefig("Marks_Distributuion.png", dpi=300)
plt.show()


plt.figure(figsize=(6,6))
performance_count=df.groupby('Performance')['marks'].count()
plt.pie(performance_count.values,labels=performance_count.index,autopct='%1.1f%%')
plt.title('Performance Percentage')
plt.savefig("Performance_Percentage.png", dpi=300)
plt.show()


plt.figure(figsize=[6,4])
sns.boxplot(y=df['marks'])
plt.grid(True)
plt.title('Marks spread')
plt.savefig("Marks_spread.png", dpi=300)
plt.show()


sns.boxplot(y=df['marks'],x=df['city'])
plt.grid(True)
plt.title('City wise Marks spread')
plt.savefig("City_wise_marks_spread.png", dpi=300)
plt.show()


plt.figure(figsize=(6,4))
plt.scatter(df['attendance'],df['marks'])
plt.xlabel('Attendance')
plt.ylabel('Marks')
plt.title('Attendance vs Marks')
plt.grid(True)
plt.savefig("Attendance_vs_marks.png", dpi=300)
plt.show()


plt.figure(figsize=(6,6))
sns.heatmap(df[['marks','attendance','age']].corr(),annot=True)
plt.title('Correlation Heatmap')
plt.savefig("Correlation_Heatmap.png", dpi=300)
plt.show()