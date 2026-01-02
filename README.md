# 🧠 TinyStories SLM – Language Model from Scratch

This repository contains a **Small Language Model (SLM)** implemented **entirely from scratch** using PyTorch and trained on the **TinyStories dataset**.  
The goal of this project is to understand and demonstrate the **core building blocks of modern LLMs** without relying on high-level libraries.

---

## 📌 Project Highlights

- Transformer-based **causal language model**
- Implemented **from scratch**
  - Tokenization
  - Embeddings
  - Multi-Head Self-Attention
  - Feed Forward Networks
  - Layer Normalization
- Trained on **TinyStories dataset**
- Supports **text generation**
- Designed to be easily extended to **domain-specific data**

---

## 🏗️ Architecture Overview

- Token Embedding + Positional Embedding
- Multi-Head Self Attention
- Feed Forward Network
- Residual Connections
- Layer Normalization
- Autoregressive decoding

This model follows a **GPT-style decoder-only architecture**.

---

## 📂 Project Structure

slm-from-scratch/
│
├── data/
│ ├── tinystories.txt # Training data
│ └── preprocess.py # Tokenization & preprocessing
│
├── model/
│ ├── transformer.py # Transformer blocks
│ ├── attention.py # Multi-head self-attention
│ └── config.py # Model hyperparameters
│
├── train.py # Training loop
├── generate.py # Text generation
├── requirements.txt
└── README.md

yaml
Copy code

---

## ⚙️ Installation

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
2️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
📊 Dataset
TinyStories Dataset

Designed for training small-scale language models

Clean, short, and structured stories for efficient learning

You can replace this dataset with domain-specific data (e.g., payroll, healthcare, finance).

🚀 Training the Model
bash
Copy code
python train.py
Key configurations (in config.py):

Vocabulary size

Context length

Number of layers

Number of heads

Embedding dimension

✍️ Text Generation
bash
Copy code
python generate.py
Example output:

css
Copy code
Once upon a time, a small cat found a magic hat...
🔄 Extending to Domain-Specific Data
This model can be fine-tuned or retrained on:

Payroll services (Paycom-style data)

Healthcare documents

Legal or financial text

Steps:

Replace dataset in data/

Re-run preprocessing

Train again

🧪 Learning Objectives
Understand how transformers work internally

Learn how LLMs are trained from scratch

Gain hands-on experience with:

Attention mechanisms

Tokenization

Autoregressive generation

🛠️ Tech Stack
Python

PyTorch

NumPy

📈 Future Improvements
Add validation & perplexity metrics

Mixed precision training

Checkpointing & resume training

FastAPI inference endpoint

Docker & Azure deployment

RAG integration for enterprise data

👤 Author
Vineeth Kumar Reddy Gadi

AI / ML Engineer

Focus: Generative AI, LLMs, NLP

⭐ Acknowledgements
TinyStories Dataset

Transformer architecture (Vaswani et al.)

nanoGPT inspiratio