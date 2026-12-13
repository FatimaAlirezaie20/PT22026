import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

spam = [
    "Congratulations! You won a free iPhone, click here to claim",
    "URGENT: your account is suspended, verify your password now",
    "Win cash prizes now!!! Limited time offer",
    "Free entry in a weekly competition, text WIN to 80085",
    "You have been selected for a $1000 gift card, claim today",
    "Cheap meds online, no prescription needed, buy now",
    "Lowest prices on watches, click the link and save 80%",
    "Make money fast from home, no experience needed",
    "Your loan is approved, send your bank details to receive funds",
    "Exclusive deal just for you, act now before it expires",
]
ham = [
    "Hi, are we still meeting for lunch tomorrow?",
    "Please find the attached report for the project meeting",
    "Can you send me the homework notes from class?",
    "Don't forget to submit the assignment by Friday",
    "Thanks for your help yesterday, I really appreciate it",
    "The lecture is moved to room 302 at 10am",
    "Let's study together for the exam this weekend",
    "Happy birthday! Hope you have a great day",
    "Reminder: team meeting at 3pm in the lab",
    "I will call you after dinner, talk later",
]

texts = spam + ham
labels = [1] * len(spam) + [0] * len(ham)

model = Pipeline([
    ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english")),
    ("nb", MultinomialNB()),
])
model.fit(texts, labels)

joblib.dump(model, "model.pkl")
print("Model trained and saved to model.pkl")