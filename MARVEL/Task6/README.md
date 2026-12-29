# Task 6: Build Your Own Brain
## Linear Regression from Scratch

### Objective
To implement a Linear Regression model from scratch using NumPy and Gradient Descent, and compare its performance with Scikit-learn's Linear Regression implementation.

### Dataset
**California Housing Dataset**

- Total records: 20,640
- Input features: 8
- Target variable: Median house value
- Training samples: 16,512
- Testing samples: 4,128

### Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn

### Methodology

1. Loaded the California Housing dataset.
2. Separated input features and target values.
3. Split the dataset into 80% training and 20% testing data.
4. Applied StandardScaler for feature scaling.
5. Implemented Linear Regression from scratch using NumPy.
6. Trained the model using Gradient Descent.
7. Visualized the training loss over iterations.
8. Compared different learning rates: 0.001, 0.01 and 0.05.
9. Evaluated the custom model using MSE, MAE and R².
10. Compared the results with Scikit-learn's Linear Regression.

### Gradient Descent

The model updates its weights and bias iteratively to minimize Mean Squared Error.

**Prediction equation:**

y = Xw + b

**Loss function:**

MSE = (1/n) Σ(y_predicted - y_actual)²

### Model Performance

| Metric | Custom Model | Scikit-learn |
|---|---:|---:|
| MSE | 0.554580 | 0.555892 |
| MAE | 0.535207 | 0.533200 |
| R² Score | 0.576789 | 0.575788 |

### Observations

- Gradient Descent successfully reduced the training loss.
- Feature scaling helped the model train effectively.
- Different learning rates affected the speed of convergence.
- The custom implementation achieved performance comparable to Scikit-learn.
- Both models achieved an R² score of approximately 0.576.

### Conclusion

Linear Regression was successfully implemented from scratch using NumPy and Gradient Descent. The results were compared with Scikit-learn's implementation and showed similar predictive performance.

This task helped demonstrate the working principles of Linear Regression, gradient calculation, parameter updates, feature scaling and model evaluation.
