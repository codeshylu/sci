import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# simple local dataset (no downloads)
rng = np.random.default_rng(0)
x = rng.normal(50, 10, size=200)
y = 0.25 * x + rng.normal(0, 2, size=200)

fig = plt.figure(figsize=(5.12, 5.12), dpi=100)  # 5.12 in * 100 dpi = 512 px
sns.scatterplot(x=x, y=y)
plt.xlabel("total_bill")
plt.ylabel("tip")
plt.title("Seaborn Scatter (512x512)")

fig.savefig("chart.png", dpi=100)  # exactly 512x512
plt.close(fig)