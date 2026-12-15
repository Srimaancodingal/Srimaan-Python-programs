import numpy as np

print ("="* 55)
print ("India vs Australia --------- ODI SERIES ANALYSER")

India = np.array([223, 224, 753, 653, 123 , 978 , 235, 999 , 200, 145])
Aus = np.array([222 , 223, 752, 573 , 299, 123, 1257 , 987 , 340 , 294])

print ("Raw score card")
print (f"{'Match':<10} {'India' :>8} {'Australia':>12} {'Winner':>15}")

for i in range(10):
    winner = "India" if India[i] > Aus[i] else "Australia"
    print (f"Match{i+1:<4} {India[i]:>8}{Aus[i]:>12}{winner:>15}")

def stats(team, name):
    print (f"{team}----- Performance Stats")
    print (f"Average Score :  {np.mean(team):.1f}")
    print (f"Highest Score :  {np.max(team)}(Match{np.argmax(team)+1})")
    print (f"Lowest Score :  {np.min(team)}(Match{np.argmin(team)+1})")
    print (f"Standard Avaiation{np.std(team):.1f}")
    print (f"Total runs {np.sum(team)}")
    top = np.argsort(team)[::-1][:3]
    print ("Top three scores", (team)[top])
    print ("In matches", [f"Match{i+1}" for i in top])

stats(India, "INDIA")
stats (Aus, "AUSTRALIA")




     
