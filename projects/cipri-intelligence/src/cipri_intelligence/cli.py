import argparse
from .model import train_and_evaluate

def main() -> None:
    parser = argparse.ArgumentParser(description="Run the CIPRI INTELLIGENCE ML baseline")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    _, result = train_and_evaluate(args.seed)
    print(f"Accuracy: {result.accuracy:.4f}")
    print(f"ROC-AUC:  {result.roc_auc:.4f}")
    print(f"Train/test: {result.train_size}/{result.test_size}")
    print(result.report)

if __name__ == "__main__":
    main()
