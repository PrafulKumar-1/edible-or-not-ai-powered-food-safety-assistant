```markdown
# Edible or Not: AI-Powered Food Safety Assistant

## Overview

This project aims to develop a deep learning model capable of identifying potentially unsafe or spoiled food items from images. By leveraging image recognition techniques, "Edible or Not" seeks to reduce foodborne illnesses by providing users with a tool to quickly assess the safety of their food before consumption. This is achieved through a trained model that analyzes images and provides a prediction on whether the food item is likely safe to eat or potentially spoiled.

## How to Run

To run this project, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    This command installs all necessary Python packages listed in the `requirements.txt` file.

3.  **Run the main script:**
    ```bash
    python main.py <path_to_image>
    ```
    Replace `<path_to_image>` with the actual path to the image you want to analyze. For example: `python main.py images/apple.jpg`

## Example Output

The script will output a prediction indicating whether the food item in the provided image is likely "Edible" or "Not Edible" along with a confidence score. For example:

```
Prediction: Edible
Confidence: 0.95
```

This output suggests that the model predicts the food item is safe to eat with a 95% confidence level.
```