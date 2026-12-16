import numpy as np

print ("="*55)
print ("---------------------OLYMPIC WINNERS 2026----------------------------")

India = np.array([ 987, 222, 340, 1257, 573, 123, 752, 294, 223, 299])
us = np.array([15, 1087, 642, 193, 875, 51, 426, 769, 238, 991])

print ("Raw score card")
print (f"{'Sport':<10} {'India' :>8} {'America':>12} {'Winner':>15}")

for i in range(10):
    winner = "India" if India[i] > us[i] else "America"
    print (f"Game{i+1:<4} {India[i]:>8}{us[i]:>12}{winner:>15}")

def stats(team, name):
    print (f"{team}----- Performance Stats")
    print (f"Average Score :  {np.mean(team):.1f}")
    print (f"Highest Score :  {np.max(team)}(Game{np.argmax(team)+1})")
    print (f"Lowest Score :  {np.min(team)}(Game{np.argmin(team)+1})")
    print (f"Game{i+1:<4} {India[i]:>8}{us[i]:>12}{winner:>15}")
    print (f"Total score {np.sum(team)}")
    top = np.argsort(team)[::-1][:3]
    print ("Top three scores", (team)[top])
    print ("In sports", [f"Game{i+1}" for i in top])

stats(India, "INDIA")
stats (us, "UNITED STATES OF AMERICA")
