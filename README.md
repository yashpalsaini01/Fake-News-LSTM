# 📰 Fake News Detection Using LSTM

A Deep Learning-based web application that classifies news articles as **Real** or **Fake** using a Long Short-Term Memory (LSTM) neural network.

---

# 📌 Project Overview

The **Fake News Detection** project uses Natural Language Processing (NLP) and Deep Learning to identify whether a news article is genuine or fake based on its textual content.

The text is preprocessed through cleaning, tokenization (or encoding), and sequence padding before being fed into an **LSTM (Long Short-Term Memory)** network. LSTM is well-suited for text classification because it can capture long-term dependencies and contextual information within sentences.

The trained model is saved in the **`.keras`** format and deployed using **Streamlit**, providing an easy-to-use web interface where users can paste a news article or headline and receive an instant prediction.

---

# 🚀 Features

* Predicts whether a news article is **Real** or **Fake**
* Built using Deep Learning (LSTM)
* Performs NLP text preprocessing
* Interactive Streamlit web application
* Fast and real-time predictions
* Simple and user-friendly interface

---

# 🛠️ Technologies Used

* Python
* TensorFlow
* Keras
* NumPy
* Pandas
* Scikit-learn
* Streamlit
* Pickle

---

# 📂 Dataset

The dataset contains news articles labeled as:

* **Real News**
* **Fake News**

The text data is used to train the LSTM model to distinguish between authentic and misleading news articles.

---

# ⚙️ Project Workflow

```text
News Article
      │
      ▼
Text Cleaning
      │
      ▼
Tokenization / Encoding
      │
      ▼
Sequence Padding
      │
      ▼
Embedding Layer
      │
      ▼
LSTM Network
      │
      ▼
Dense Layer
      │
      ▼
Prediction
      │
      ▼
Real News / Fake News
```

---

# 🧠 Model Architecture

* Embedding Layer
* LSTM Layer
* Dense Layer
* Sigmoid Activation Function

---

# 📊 Model Evaluation

The model can be evaluated using:

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

---

# 📁 Project Structure

```text
Fake-News-Detection/
│── app.py
│── fake_news_model.keras
│── tokenizer.pkl
│── requirements.txt
│── README.md
```

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/fake-news-detection.git
```

Move into the project directory:

```bash
cd fake-news-detection
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

# 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

Deployment steps:

1. Push the project to GitHub.
2. Log in to Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Select **app.py** as the entry point.
5. Deploy the application.

---

# 📷 Application Preview

Add screenshots of your application here.

Suggested screenshots:

* Home Page
* News Input
* Prediction Result

---

# 🔮 Future Improvements

* Improve text preprocessing.
* Train on a larger and more diverse dataset.
* Use Bidirectional LSTM for improved performance.
* Experiment with Transformer-based models such as BERT.
* Display prediction confidence scores.
* Support multilingual fake news detection.

---

# ⚠️ Disclaimer

This project is developed for educational and research purposes. The model predicts whether news is likely to be real or fake based on patterns learned from the training data. Predictions should not be treated as definitive fact, and important information should always be verified through trusted and reliable news sources.

---

# 👨‍💻 Author

**Yashpal**

If you found this project helpful, consider giving it a ⭐ on GitHub.
