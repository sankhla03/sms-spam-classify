import streamlit as st
import pickle
import nltk
from nltk.corpus import stopwords
import string
from nltk.stem.porter import PorterStemmer 
nltk.download('punkt')
nltk.download('stopwords')
ps = PorterStemmer()


def transform_text(text):
    #this convert in to lower case
    text = text.lower()
    #it break in to words
    text = nltk.word_tokenize(text)

    #for removing special characters 
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)
tf = pickle.load(open('vectorizer.pk1', 'rb'))
model = pickle.load(open('model.pk1', 'rb'))

st.title("Email/SMS Spam Classifier")
input_sms = st.text_area("Enter the message")

#steps..
#1. Preprocess
transformed_sms = transform_text(input_sms)
#2. Vectorize
if st.button("Predict"):
    vector_input = tf.transform([transformed_sms])
    result = model.predict(vector_input)[0]


# vector_input = tf.transform([transformed_sms])
# #3. Predict
# result = model.predict(vector_input)[0]
# #4. Display
    
    if result == 1:
        st.header("Spam")
    else:
        st.header("Not Spam")
