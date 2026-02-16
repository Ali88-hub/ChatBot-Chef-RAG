# 🍳 Cooking Expert - AI-Powered Recipe Assistant

An intelligent chatbot trained on 64,000 cooking recipes, leveraging advanced RAG (Retrieval-Augmented Generation) techniques to provide expert cooking advice, recipe recommendations, and culinary guidance.

## 🌟 Features

- **Massive Recipe Knowledge Base**: Trained on 64,000+ diverse cooking recipes
- **Real-time Streaming Responses**: Smooth, ChatGPT-style response streaming
- **Context-Aware Conversations**: Maintains conversation history for natural dialogue
- **Advanced RAG Pipeline**: Optimized retrieval with chunking, reranking, and query rewriting
- **Fast & Accurate**: Powered by Groq LLM and HuggingFace embeddings
- **User-Friendly Interface**: Clean Streamlit web interface

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.8+
pip
```

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd cooking-expert
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
# Create .env file
GROQ_API_KEY=your_groq_api_key_here
```

4. **Run the application**
```bash
streamlit run main.py
```

5. **Access the app**
Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure
```
cooking-expert/
├── main.py                      # Streamlit application entry point
├── src/
│   ├── model_loader.py         # LLM and embedding model initialization
│   └── engine.py               # Chat engine configuration
├── evaluation/
│   └── evaluation_engine.py    # RAG pipeline evaluation framework
├── data/                       # 64,000 cooking recipes dataset
├── requirements.txt
└── README.md
```

## 🔧 Configuration

### Model Components

- **LLM**: Groq (Fast inference, high-quality responses)
- **Embeddings**: HuggingFace (Semantic search optimization)
- **Chat Engine**: CondensePlusContextChatEngine (Context preservation)

### Customization

Modify model parameters in `src/model_loader.py`:
```python
def initialise_llm():
    return Groq(
        model="llama-3.1-70b-versatile",  # Change model here
        temperature=0.7,                   # Adjust creativity
        max_tokens=2048                    # Response length
    )
```

## 💬 Usage Examples

**Recipe Search:**
```
User: "How do I make perfect risotto?"
Bot: [Provides detailed risotto recipe with techniques and tips]
```

**Ingredient Substitutions:**
```
User: "What can I use instead of eggs in baking?"
Bot: [Lists egg substitutes with conversion ratios]
```

**Cooking Techniques:**
```
User: "What's the difference between braising and stewing?"
Bot: [Explains cooking methods with examples]
```

**Meal Planning:**
```
User: "Suggest a 3-course Italian dinner menu"
Bot: [Curates appetizer, main, and dessert with recipes]
```

## 🧪 Evaluation Pipeline

The application includes a comprehensive evaluation framework to optimize RAG performance:
```bash
python evaluate.py
```

### Evaluation Stages

1. **Baseline Evaluation** - Tests default retrieval performance
2. **Chunking Strategies** - Optimizes document segmentation
3. **Reranker Strategies** - Improves result relevance
4. **Query Rewriting** - Enhances search query quality

### Metrics Tracked

- Retrieval Accuracy
- Response Relevance
- Context Precision
- Answer Faithfulness
- Latency

## 🎯 Key Technologies

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **LLM** | Groq (Llama 3.1) |
| **Embeddings** | HuggingFace Transformers |
| **Vector Store** | LlamaIndex |
| **RAG Framework** | LlamaIndex Core |

## 📊 Dataset

- **Size**: 64,000 recipes
- **Coverage**: International cuisines, dietary restrictions, skill levels
- **Format**: Structured recipe data with ingredients, instructions, and metadata
- **Sources**: Curated from reputable cooking databases

## 🔐 API Keys Required

1. **Groq API Key** (Required)
   - Sign up at [https://console.groq.com](https://console.groq.com)
   - Add to `.env`: `GROQ_API_KEY=your_key`

2. **HuggingFace Token** (Optional, for advanced models)
   - Get from [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
   - Add to `.env`: `HF_TOKEN=your_token`

## 🐛 Troubleshooting

**Issue: Vertical text responses**
- Fixed in latest version using `st.empty()` placeholder

**Issue: Slow responses**
- Check your internet connection
- Verify Groq API key is valid
- Consider reducing `max_tokens` in configuration

**Issue: Import errors**
```bash
pip install --upgrade llama-index llama-index-llms-groq llama-index-embeddings-huggingface
```

**Issue: Out of memory**
- Reduce batch size in evaluation
- Use lighter embedding model
- Close other applications

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


## 👥 Authors

- Ali Akil https://github.com/Ali88-hub

## 🙏 Acknowledgments

- Recipe dataset contributors
- Groq for fast LLM inference
- LlamaIndex for RAG framework
- Streamlit for the web interface
- HuggingFace for embeddings

## 📧 Contact


## 🔮 Future Enhancements

- [ ] Multi-language support
- [ ] Image recognition for ingredients
- [ ] Meal planning calendar
- [ ] Shopping list generation
- [ ] Nutritional analysis
- [ ] User recipe submissions
- [ ] Voice interface integration
- [ ] Mobile app version

---

**⭐ If you find this project helpful, please star the repository!**

Made with ❤️ and 64,000 recipes
