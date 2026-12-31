# Shopping Agent 🛒🤖

An AI-powered shopping assistant that combines multimodal product image analysis, database-backed product search, and a reviews API. Built with Python and managed using `uv`.

## ✨ Features

- **Multimodal Image Analysis**: Upload a product image and automatically extract key product attributes as a structured JSON object using base64-encoded vision model calls (`describe_product_image`).
- **Product Search**: Query a local SQLite product catalog (`store.db`) directly using extracted image attributes or text queries (`search_products`).
- **Reviews Integration**: Dedicated `reviews_api.py` module to handle product review retrieval and integration.
- **Interactive App Interface**: Entry-point application (`app.py`) connecting the shopping agent to the user interface.

## 📁 Project Structure

```text
.
├── resources/
│   ├── Avacodo_oil.png
│   ├── elephant.png
│   ├── honey.png
│   └── oats.png
├── src/
├── .env                  # Environment variables (API keys, etc.)
├── .gitignore
├── .python-version       # Python version specification
├── app.py                # Main application entry point
├── pyproject.toml        # Project metadata and dependencies
├── README.md
├── reviews_api.py        # API logic for product reviews
├── shopping_agent.py     # Core AI agent logic & tools (image analysis, product search)
├── store.db              # SQLite database for products
└── uv.lock               # Locked dependency versions
```

## 🛠️ Tech Stack

- **Language**: Python
- **Package Manager**: [uv](https://github.com/astral-sh/uv)
- **Database**: SQLite (`store.db`)
- **AI / LLM Framework**: LangChain (`HumanMessage` multimodal messaging)

## 🚀 Getting Started

### Prerequisites

- Python (version specified in `.python-version`)
- `uv` installed on your system

### Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/vijaybirju/Shopping-agent.git](https://github.com/vijaybirju/Shopping-agent.git)
   cd Shopping-agent
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Configure environment variables**

   Create a `.env` file in the root directory and add your required API keys:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```
   *(Update this variable name if you are using a different LLM provider.)*

4. **Run the application**
   ```bash
   uv run app.py
   ```
   *(Or use `uv run streamlit run app.py` if built with Streamlit.)*

## 🔍 Core Functions (`shopping_agent.py`)

- `describe_product_image(image_path: str) -> str`: Reads a local product image, encodes it to base64 with the appropriate MIME type, sends it to the vision-capable LLM via `HumanMessage`, and returns structured product attributes in JSON format.
- `search_products`: Queries the local SQLite database (`DB_PATH` → `store.db`) to find matching products.

## 📦 Sample Resources

The `resources/` folder includes sample images for testing multimodal product lookup:
- `Avacodo_oil.png`
- `elephant.png`
- `honey.png`
- `oats.png`

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
