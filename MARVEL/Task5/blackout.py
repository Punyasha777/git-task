import os
import numpy as np
import matplotlib.pyplot as plt

here = os.path.dirname(os.path.abspath(__file__))
data = np.load(os.path.join(here, "encoded.npy"), allow_pickle=False)

grid = data.reshape(12, 12)   # 144 values -> 12x12
decoded = grid.T              # the flat data was written column by column

plt.imshow(decoded, cmap="gray")
plt.axis("off")
plt.title("Operation Blackout")
plt.savefig(os.path.join(here, "solution.png"), dpi=200, bbox_inches="tight")
plt.show()
