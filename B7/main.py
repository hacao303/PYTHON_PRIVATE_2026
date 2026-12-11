import numpy as np

scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
scores_array = np.array(scores, dtype=float)

print("Bài 1 - Mảng điểm:\n", scores_array)
print("Bài 1 - Shape:", scores_array.shape)
print("Bài 1 - Số chiều:", scores_array.ndim)
print("Bài 1 - Số phần tử:", scores_array.size)
print("Bài 1 - Cột Git (chỉ số 1):", scores_array[:, 1])

student_means = scores_array.mean(axis=1)
subject_means = scores_array.mean(axis=0)
high_scores = scores_array[scores_array >= 8]

student_means_display = np.array2string(
    student_means,
    separator=", ",
    formatter={"float_kind": lambda value: f"{value:.2f}"},
)
print("\nBài 2 - Trung bình mỗi học viên:", student_means_display)
print("Bài 2 - Trung bình mỗi môn:", subject_means)
print("Bài 2 - Điểm từ 8 trở lên:", high_scores)

celsius = np.array([25, 27, 26, 30, 28, 24, 29], dtype=float)
fahrenheit = celsius * 9 / 5 + 32

print("\nBài 3 - Mảng Celsius:", celsius)
print("Bài 3 - Trung bình Celsius:", celsius.mean())
print("Bài 3 - Thấp nhất Celsius:", celsius.min())
print("Bài 3 - Cao nhất Celsius:", celsius.max())
print("Bài 3 - Mảng Fahrenheit:", fahrenheit)
print("Bài 3 - Số phần tử trong mảng Fahrenheit:", fahrenheit.size)
