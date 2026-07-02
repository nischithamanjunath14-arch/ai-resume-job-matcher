# AI-Powered Resume Job Description Matcher

This project compares a resume with a job description and estimates how closely they match using Natural Language Processing (NLP). It uses TF-IDF Vectorization and Cosine Similarity to calculate a match percentage, making it easier to understand how relevant a resume is for a particular job role.

## Features

- Compare a resume with a job description
- Calculate a match percentage based on text similarity
- Uses TF-IDF Vectorization for feature extraction
- Uses Cosine Similarity to measure relevance
- Simple and easy-to-understand Python implementation

## Tech Stack

- Python
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity

## Project Structure

```
AI-Resume-JD-Matcher/
│
├── app.py
├── requirements.txt
├── README.md
├── utils/
│   ├── preprocess.py
│   └── matcher.py
├── data/
│   ├── sample_resume.txt
│   └── sample_job_description.txt
└── screenshots/
```

## Getting Started

### Clone the repository

```bash
git clone https://github.com/yourusername/AI-Resume-JD-Matcher.git
```

### Install the required packages

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

## Example Output

```
Resume Match Score: 82.47%
```

## How It Works

1. The application reads the resume and job description.
2. Both documents are cleaned and processed.
3. TF-IDF Vectorization converts the text into numerical vectors.
4. Cosine Similarity compares the vectors.
5. The similarity score is displayed as the resume match percentage.

## Future Improvements

Some features that can be added in future versions include:

- Support for PDF and DOCX resumes
- Automatic keyword extraction
- Missing skills analysis
- ATS score estimation
- Resume improvement suggestions
- Streamlit-based web interface
- Better text preprocessing and visualization

## Why I Built This Project

I built this project to explore how NLP techniques can be used to solve a real-world problem. Recruiters often compare resumes with job descriptions, and this application demonstrates a simple approach to measuring that similarity using machine learning techniques.

## Author

**Your Name**

Feel free to explore the project, suggest improvements, or contribute.