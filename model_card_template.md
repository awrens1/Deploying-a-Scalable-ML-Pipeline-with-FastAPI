# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details
This model uses a Random Forest Classifier to predict whether an individuals annual income
is above $50,000 or less than $50,000. The model uses a random state of 42 for reproducibility.

## Intended Use
The model is intended for educational purposes on how machine learning can predict income categories.

## Training Data
The model was trained using 80% of the dataset. Categorical features were converted into numerical
values using one-hot encoding.

## Evaluation Data
The remaining 20% of the dataset was used to evaluate the model on unseen data.

## Metrics
The model was evaluated using precision, recall, and F1 score.
-Precision: 0.7419 (74.19%)
-Recall: 0.6384 (63.84%)
-F1 Score: 0.6863 (68.63%)

## Ethical Considerations
The dataset contains private information such as race and sex. The model may perform differently
between demographic groups and could produce biased predictions. It should not be used for hiring
or financial decisions.

## Caveats and Recommendations
The dataset contains more individuals earning less than or equal to $50,000 than individuals
earning more than $50,000. This imbalance may affect how the model performs. Additional training
and data could improve the model.