English to German Neural Machine Translation

An AI-powered web application that translates English text into German using the **MarianMT Transformer model** from Hugging Face. The application is built with **Python, PyTorch, Transformers, and Flask**.

🚀 Features

- 🇬🇧 English-to-German translation
- 🤖 MarianMT Transformer model
- 🧠 Pre-trained NLP model
- ⚡ GPU support with CUDA
- 💻 CPU support
- 🌐 Flask web interface
- 📊 BLEU score evaluation using SacreBLEU
- 🔤 Automatic text tokenization

 Model

The project uses the pre-trained:

**Helsinki-NLP/opus-mt-en-de**

It is a MarianMT-based Transformer model designed for English-to-German translation.

🔄 Workflow

```text
English Text
     ↓
Flask Web Application
     ↓
MarianMT Tokenizer
     ↓
Transformer Model
     ↓
German Translation
     ↓
Display Result
🛠️ Technologies Used
Python
Flask
PyTorch
Hugging Face Transformers
MarianMT
SentencePiece
SacreBLEU
HTML/CSS
📁 Project Structure
english-german-translation-transformer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
⚙️ Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/english-german-translation-transformer.git

Navigate to the project:

cd english-german-translation-transformer

Create a virtual environment:

python -m venv eng_ger_env

Activate it on Windows:

eng_ger_env\Scripts\activate

Install dependencies:

pip install -r requirements.txt
▶️ Run the Application
python app.py

Open:

http://127.0.0.1:5000

Enter English text and receive the German translation.

🧪 Example

Input:

Hello, how are you?

Output:

Hallo, wie geht es dir?
📊 BLEU Evaluation

The project includes SacreBLEU support for evaluating machine translation quality by comparing generated translations with reference translations.

🔮 Future Improvements
Support for multiple language pairs
Speech-to-text translation
Text-to-speech output
REST API integration
Cloud deployment
Document and PDF translation
Mobile application
Improved translation performance
⚠️ Limitations
Currently supports English-to-German translation only.
Input length is limited to 128 tokens.
Translation quality depends on the pre-trained MarianMT model.
The model may be downloaded from Hugging Face on the first run.
👩‍💻 Author

Siddhi Kurhade

B.Tech – Artificial Intelligence and Machine Learning