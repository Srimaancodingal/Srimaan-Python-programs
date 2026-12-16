import pandas as pd
print ("*******STUDENT REPORT CARD ANALYSER*******")
data = {
    "Name":["Aarav", "Priya", "Rohan", "Sneha", 
            "Kiran","Meera", "Arjun", "Divya", "Rahul", "Ananya",
            "Vikram", "Pooja", "Siddharth", "Riya", "Aditya",
             "Nisha", "Kabir", "Tanya", "Ishaan", "Simran"],
 "Math": [87,45,72,11,38,65,88,54,76,93,42,79,85,61,70,55,100,47,12,95],

"Science":[78,52,98,88,41,71,82,49,80,2,39,74,90,1,65,60,100,50,77,56],

"English" : [82,61,74,85,55,68,79,62,71,87,48,80,83,70,73,100,3,58,69,92],

"History":[75,58,65,80,42,72,77,55,10,84,44,76,88,63,67,59,100,52,72,88],

"CS":[91,48,80,94,35,63,95,57,85,96,40,82,92,67,78,61,90,100,88,97]        
}
df = pd.DataFrame(data)

subjects = ['Math', 'Science', 'English', 'History', 'CS']

df["Total"] = df[subjects].sum(axis=1)
df["Average"]= df['Total']/5

def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 60:
            return "B"
    elif avg >= 50:
            return "C+"
    elif avg >= 40:
            return "C"
    elif avg >= 35:
            return "D"
    else:
          return "F "

df["Grade"] = df["Average"].apply(get_grade)
df['Status']= "PASS"

for i in range(len(df)):
      for j in subjects:
            if df.loc[i,j]<35:
                  df.loc[i ,"Status" ]= 'FAIL'

print ("STUDENT PORTFOLIO")
print (df[["Name", "Total", "Average", "Grade", "Status"]].to_string(index = False))

print ("-"*75)

passed = df[df["Status"]== 'PASS']
print ("\n STUDENTS PASSED : ", len(passed),"/" , len(df))
print ("-"*75)

top5 = passed.sort_values("Average", ascending= False).head(5)
print(top5[["Name", "Average", "Grade"]].to_string(index= False))


topper = passed.sort_values("Average", ascending= False).head(1)
print(topper[["Name", "Average", "Grade"]].to_string(index= False))


