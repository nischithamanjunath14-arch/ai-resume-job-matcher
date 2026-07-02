from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume = open("data/sample_resume.txt").read()
jd = open("data/sample_job_description.txt").read()

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform([resume, jd])

score = cosine_similarity(vectors[0], vectors[1])[0][0]

print(f"Match Score: {score*100:.2f}%")