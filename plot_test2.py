import matplotlib.pyplot as plt
import matplotlib.animation as animation

jours = ["Lundi", "Mardi", "Mercredi", "jeudi", "vendredi"]
minutes = [30, 45, 20, 25, 35]
couleurs = ["#B59410", "#4C72B0", "#DD8452", "#55A868", "#C44E52"]

fig, ax = plt.subplots()
bars = ax.bar(jours, [0]*5, color=couleurs, edgecolor="black")
ax.set_ylim(0, max(minutes) + 10)
ax.set_title("Minutes par jour")
ax.set_ylabel("Minutes")

def update(frame):
    for bar, target in zip(bars, minutes):
        current = bar.get_height()
        if current < target:
            bar.set_height(min(target, current + 2))
    return bars

ani = animation.FuncAnimation(fig, update, frames=30, interval=50, blit=False)
plt.show()

