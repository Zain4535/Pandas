import pandas as pd

df = pd.read_csv("Messy_Employment_India_Dataset.csv", encoding= "latin1")

#df = pd.read_json("Messy_Employment_India_Dataset.json")
#df = pd.read_excel("Messy_Employment_India_Dataset.xlsx")
#print(df)

#SAVING
#data = {
#    "Name": ['ram','sham','Ali','zain'],
 #   "Age": [18,19,20,32],
  #  "City": ['karachi', 'lahore', 'islamabad','karachi']
#}

#df = pd.DataFrame(data)
#print(df)
#To remove index 0,1,2 just add index = false
#df.to_csv("Output.csv")#,index=False)

print(df.head())
print(df.info())
print(df.describe())
print(df.shape)
print(df.columns)

'''
    SELECTING AND FILTERING SPECIFIC COLUMNS
'''
print("selecting single column would give in series")
print(df["Education"])
print("selecting Multiple column would give in dataframe")
print(df[["Education","Age Group","Monthly Salary (INR)"]])

#Dealing with rows

high_salary = df[df['Monthly Salary (INR)'] > 100000]
print("Employees with High salary")
print(high_salary)


#MUlTIPLE CONDITIONING
Filtered = df[(df['Monthly Salary (INR)'] > 100000) & (df["Education"] == "Bachelor's") & (df["Status"] == "EMPLOYED")]
print("Employees with High salary and Education level till Bachelpr's")
print(Filtered)


#Data modification
print(df)
df["Bonus"] = df['Monthly Salary (INR)'] * 0.1
print(df)

#We can also use insert() to make columns and use this via telling location where we want to add insert(loc,colnam,data)
df.insert(2,'Yearly Bonus', (df["Monthly Salary (INR)"]*0.01))
print(df)

#Toupdate specific value in column use loc
df.loc[0,'Monthly Salary (INR)'] = 55000
print(df)

#Updating an existing column
df["Monthly Salary (INR)"] =df["Monthly Salary (INR)"] + df['Monthly Salary (INR)'] * 0.15
print(df)

#To delete a column
df.drop(columns=["Bonus"], inplace= True)
print(df)

#Cleaning data
print(df.isnull().sum())

#df.dropna(axis = 0, inplace= True)
#print(df)

df["Monthly Salary (INR)"].fillna(df["Monthly Salary (INR)"].mean(), inplace= True )
df["Years of Experience"].fillna(int(df["Years of Experience"].mean()), inplace= True )
df["Status"].fillna("Unemployed", inplace= True )
df.interpolate(method="linear",axis=0,inplace= True)
df.dropna(axis = 0, inplace= True)
print(df)
print(df.isnull().sum())
#print(df.describe())
print(df.info())

#To sort data: sortvalue(by='column',True for asc/false for desc,inplace=true/false)
#df.sort_values(by="Monthly Salary (INR)", inplace= False)
#print(df)

'''
GROUP BY 
'''
df.groupby("Years of Experience")["Monthly Salary (INR)"].sum()
print(df.groupby("Years of Experience")["Monthly Salary (INR)"].sum())
print(df.groupby(["Years of Experience","Status"])["Monthly Salary (INR)"].sum())

'''
MERGING AND CONCATINATING DATAFRAMES
'''
#pd.merge("col1",col2, on= "kiss key pr krna hai jesay customer id",how kesay inner join outer join konsa krna/left/right)

df_region1 = pd.DataFrame(
    {
        'CustomerID' : [1,2],
        'Name':['Zain','Ali']

    }
)

df_region2 = pd.DataFrame(
    {
        'CustomerID' : [3,4],
        'Name':['Zaid','Fahaad']

    }
)
df_concat = pd.concat([df_region1,df_region2], axis=0, ignore_index=True)
# to do horizonatlly set axis to 1
print(df_concat)
print(df)
print(df.info())