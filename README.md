# 🧩 streamlit-generate-component

A simple CLI to quickly scaffold custom components for Streamlit.

It generates everything you need to get started:

- HTML
- CSS
- JavaScript
- Python wrapper using `st.components.v2.component`

Ideal for developers who want to organize their components and start quickly with a ready-to-use template.


## 🚀 Installation

pip install streamlit-generate-component


## ⚡ Usage

streamlit-generate-component my_component  
or  
streamlit-gc my_component  
or  
st-gc my_component

This will generate:
```
my_component/
├── __init__.py
├── my_component.py
├── my_component.html
├── my_component.css
└── my_component.js
```


## 🧪 Example
```
import streamlit as st
from my_component import my_component

my_component()
```


## 🔥 Features

- One-command component scaffolding
- Organized structure
- Ready to plug into any Streamlit app


## 🛠 Requirements

- Python 3.8+
- Streamlit

## Developer’s YouTube channel
https://www.youtube.com/@cafecombug

## 📄 License

MIT
