
import streamlit as st
import re
import pickle
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.text import one_hot
from tensorflow.keras.preprocessing.sequence import pad_sequences

nltk.download('stopwords')
 
# Load saved model + config (dumped from the Jupyter notebook via train.py)
model = load_model('fake_news_model.keras')
config = pickle.load(open('config.pkl', 'rb'))
voc_size = config['voc_size']
sent_length = config['sent_length']
 
ps = PorterStemmer()
 
st.title("📰 Fake News Classifier")
 
title_input = st.text_input("Enter news title")
 
if st.button("Predict"):
    review = re.sub('[^a-zA-Z]', ' ', title_input)
    review = review.lower().split()
    review = [ps.stem(word) for word in review if word not in stopwords.words('english')]
    review = ' '.join(review)
 
    onehot_repr = one_hot(review, voc_size)
    padded = pad_sequences([onehot_repr], padding='pre', maxlen=sent_length)
 
    pred = model.predict(padded)[0][0]
 
    if pred > 0.5:
        st.error(f"FAKE News ({pred*100:.2f}% confidence)")
    else:
        st.success(f"REAL News ({(1-pred)*100:.2f}% confidence)")