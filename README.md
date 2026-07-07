# i2i Academy - NLP

This project is a Python-based Natural Language Processing application developed for the i2i Academy NLP assignment.

The application performs sentiment analysis on English movie reviews using the IMDB Dataset of 50K Movie Reviews. It loads the dataset with Pandas, cleans the review text, calculates sentiment polarity scores using TextBlob, classifies each review as Positive, Negative, or Neutral, and saves the processed results into a new CSV file.

## Project Objective

The main goal of this project is to demonstrate how Natural Language Processing can be used to extract meaningful insights from unstructured text data.

The application analyzes written movie reviews and automatically predicts whether each review expresses a positive, negative, or neutral sentiment.

## Dataset

The project uses the IMDB Dataset of 50K Movie Reviews.

Dataset source:

https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews

The dataset contains 50,000 English movie reviews and their original sentiment labels.

Expected dataset file location:

```text
data/IMDB Dataset.csv
```

The dataset file is not included in this repository. It should be downloaded from Kaggle and placed inside the `data` folder before running the application.

## Project Structure

```text
i2i-Academy-NLP-11/
├── data/
│   └── IMDB Dataset.csv
├── output/
│   └── sentiment_results.csv
├── src/
│   └── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- Pandas
- TextBlob
- Regular Expressions
- CSV file processing

## Features

- Loads a CSV review dataset using Pandas
- Cleans raw review text
- Converts text to lowercase
- Removes HTML tags
- Removes punctuation
- Removes numbers
- Removes extra spaces
- Filters common stop words
- Calculates sentiment polarity scores using TextBlob
- Classifies reviews as Positive, Negative, or Neutral
- Prints final sentiment statistics
- Saves processed results into a new CSV file

## Sentiment Classification Logic

TextBlob returns a polarity score between -1 and 1.

The classification rules used in this project are:

```text
score > 0.1      -> Positive
score < -0.1     -> Negative
otherwise        -> Neutral
```

## Installation

Clone the repository:

```bash
git clone https://github.com/dkivrak/i2i-Academy-NLP-11.git
cd i2i-Academy-NLP-11
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Before running the application, download the dataset from Kaggle and place it in the following path:

```text
data/IMDB Dataset.csv
```

Then run:

```bash
python src/main.py
```

## Output

After execution, the application creates a new CSV file:

```text
output/sentiment_results.csv
```

The output file contains the following columns:

```text
review
sentiment
cleaned_review
sentiment_score
predicted_sentiment
```

## Sample Terminal Output

```text
Loading dataset...
Dataset loaded successfully.
Total rows: 50000
Columns: ['review', 'sentiment']
Cleaning text data...
Calculating sentiment scores...
Creating sentiment labels...

Final Sentiment Statistics:
Positive    24920
Neutral     20207
Negative     4873

Sentiment Percentages:
Positive    49.84%
Neutral     40.41%
Negative     9.75%

Analysis completed successfully.
Results saved to: output/sentiment_results.csv
```

## Notes

The original dataset already contains sentiment labels, but this project does not directly use them for prediction. Instead, it creates new sentiment scores and predicted sentiment labels using TextBlob.

The original labels are kept in the output file only for reference.
