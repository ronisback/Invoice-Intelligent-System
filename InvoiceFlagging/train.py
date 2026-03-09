from data_preprocessing import load_invoice_data, create_invoice_risk_label, apply_labels, split_data, scale_features
from model_evaluation import train_random_forest, evaluate_classifier
import joblib
from pathlib import Path

model_dir =Path("models")
model_dir.mkdir(exist_ok=True)

Features = ['invoice_quantity', 'invoice_dollars', 'Freight', 'total_item_quantity', 'total_item_dollars']
Target = 'flag_invoice'

def main():
    #load data
    df = load_invoice_data()
    df = apply_labels(df)

    #Prepare Data
    X_train, X_test, y_train, y_test = split_data(df, Features, Target)
    X_train_scaled, X_test_scaled = scale_features(X_train, X_test, model_dir/'scaler.pkl')

    #Train and evaluate model
    grid_search = train_random_forest(X_train_scaled, y_train)

    evaluate_classifier(
        grid_search.best_estimator_,
        X_test_scaled,
        y_test,
        "Random Forest Classifier" 
    )

    #Save the best model
    joblib.dump(grid_search.best_estimator_, model_dir/'predict_flag_invoice.pkl')

if __name__ == "__main__":
    main()