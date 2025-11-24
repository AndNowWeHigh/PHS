import matplotlib.pyplot as plt

plt.plot([1, 2, 5, 10], [104.75, 183.44, 228.69, 198.53], label="DB")
plt.plot([1, 2, 5, 10], [166.26, 295.64, 293.44, 207.28], label="Memory")
plt.xticks([1, 2, 5, 10])
plt.xlabel('Кількість клієнтів')
plt.ylabel('Пропускна здатність (req/s)')
plt.title('Пропускна здатність серверів при різній кількості клієнтів')
plt.legend()
plt.grid(True)
plt.show()