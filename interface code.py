import streamlit as st#Streamlit is a popular Python library used for creating interactive web applications with minimal effort.
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer
from PIL import Image


st.sidebar.title("Spam Email Detection")
# Sidebar
st.sidebar.title("Dashboard")
app_mode = st.sidebar.selectbox("Select Page", ["About Project", "Prediction"])

if app_mode == "About Project":
    # image_path = Image.open("images.jpeg")
    # st.image(image_path)
    with st.container():
        st.header("Email Spam Detection")
        st.write("""Email spam detection is the process of identifying and filtering out unsolicited or unwanted emails, commonly referred to as spam,from legitimate emails in an email system.""")
    with st.container():
        st.write("---")
        st.subheader("Dataset")
        st.write("##")
        st.write('''
        * The dataset contains 5575
         rows and 2 columns.
        * The CATEGORY column indicates whether an email is spam or not, while the MESSAGE column contains the text content of the emails."
        * The dataset exhibits a class imbalance with varying distributions between spam and non-spam messages.''')
    with st.container():
        st.write("---")
        st.subheader("Model Used ")
        st.write("##")
        st.write("Multinomial Naive Bayes")
        st.write('''
        * Algorithm Comparison: I thoroughly examined various machine learning algorithms, including Decision Trees, SVM, Logistic Regression, Random Forest, and kNN, to find the best one for spam email classification.
        
        * Performance Evaluation: Each algorithm was meticulously evaluated on crucial metrics like accuracy and precision to ensure optimal performance.
        
        * Cross-Validation: Our process involved using k-fold cross-validation, a robust technique to validate the reliability of our chosen algorithm.
        
        * Selection Process: After extensive comparison and evaluation, I selected the Multinomial Naive Bayes algorithm for its superior accuracy and precision, along with its simplicity and efficiency in handling text data.''')



elif app_mode == "Prediction":
    ps = PorterStemmer()
    def transform_text(text):
        text = text.lower()
        text = nltk.word_tokenize(text)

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


    tf = pickle.load(open('vectorized.pkl', 'rb'))
    model = pickle.load(open('model.pkl', 'rb'))

    st.title("Email Spam Detection")

    input_email = st.text_area("Enter the message")

    if st.button('predict'):

        # preprocess
        transformed_email = transform_text(input_email)
        # vectorized
        vector_input = tf.transform([transformed_email])
        # predict
        result = model.predict(vector_input)[0]

        # display
        if result == 1:
            st.header("Spam email")

        else:
            st.header("Ham email")

        st.snow()
