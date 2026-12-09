# AI-assisted contribution: made with the help of ChatGPT.
# This script plots training and validation accuracy from history.csv.

import csv
import os
import matplotlib.pyplot as plt

input_file = "ml/results/history.csv"
output_file = "ml/results/accuracy.png"

epochs = []
training_accuracy = []
validation_accuracy = []

# Read the CSV file
with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        epochs.append(int(row["epoch"]) + 1)
        training_accuracy.append(float(row["accuracy"]))
        validation_accuracy.append(float(row["val_accuracy"]))

# Find the highest validation accuracy
best_index = validation_accuracy.index(max(validation_accuracy))
best_epoch = epochs[best_index]
best_accuracy = validation_accuracy[best_index]

# Create the chart
plt.figure(figsize=(10, 6))

plt.plot(
    epochs,
    training_accuracy,
    marker="o",
    label="Training Accuracy"
)

plt.plot(
    epochs,
    validation_accuracy,
    marker="s",
    label="Validation Accuracy"
)

# Highlight the best validation accuracy
plt.scatter(
    best_epoch,
    best_accuracy,
    color="red",
    s=100,
    zorder=5,
    label=f"Best epoch: {best_epoch} ({best_accuracy:.2%})"
)

plt.annotate(
    f"Best: {best_accuracy:.2%}",
    (best_epoch, best_accuracy),
    xytext=(10, -20),
    textcoords="offset points"
)

# Add chart labels and formatting
plt.title("Training and Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.xticks(epochs)
plt.ylim(0, 1.05)
plt.grid(True)
plt.legend()

# Save the chart
os.makedirs(os.path.dirname(output_file), exist_ok=True)
plt.savefig(output_file, dpi=300, bbox_inches="tight")

# Print the results
print(f"Best validation accuracy: {best_accuracy:.4f}")
print(f"Best epoch: {best_epoch}")
print(f"Chart saved to: {output_file}")

plt.show()
