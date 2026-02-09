import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


terget_mean = 100
terget_std = 5
sample_size = 100000

## Data
data = np.random.normal(terget_mean, terget_std, sample_size)

## Plot
##... plot hidtrogram และเส้น curve6-Simgma
# bin = 100 (แบ่งข้อมูลเป็น 100 ช่วง)

plt.hist(data, bins=100, density=True, alpha=0.6, color='skyblue', label=f'Sample Data (n={sample_size})')


xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)

## คำนวน Y ตามสถิติ
P = norm.pdf(x, terget_mean, terget_std)
plt.plot(x, P, 'r', linewidth=2, label='Normal Dist. (theory)')