# AI Travel Planner with RAG 🌍✈️

An intelligent travel planning application that uses Retrieval-Augmented Generation (RAG) to create personalized travel itineraries. The system combines real-world travel information with AI to generate detailed, context-aware travel plans.

## 🚀 Features

- 📍 Destination-based travel planning
- 📅 Customizable trip duration
- 💰 Budget considerations
- 🎯 Preference-based recommendations
- 🤖 AI-powered itinerary generation
- 📚 Real-world travel information integration (RAG)

## 🛠️ Technologies Used

- **Backend Framework**: Python with Gradio
- **RAG Implementation**: ChromaDB for vector storage
- **AI Model**: OpenAI GPT-4
- **Vector Embeddings**: Sentence Transformers
- **Data Processing**: Beautiful Soup 4 for web scraping
- **Environment Management**: python-dotenv

## 📁 Project Structure

```
RAG/
├── app.py              # Main application file with Gradio UI
├── rag_engine.py       # RAG implementation and travel info fetching
├── requirements.txt    # Python dependencies
├── travel_db/         # ChromaDB vector database storage
│   ├── chroma.sqlite3
│   └── ...
└── README.md          # Project documentation
```

## 🔑 API Keys Required

Before running the application, you need to set up your API keys. Create a `.env` file in the `backend` directory with the following content:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## 🚀 How to Run

1. **Clone the repository**
```bash
git clone <repository-url>
cd RAG
```

2. **Set up Python environment**
```bash
cd backend
pip install -r requirements.txt
```

3. **Add your API keys**
- Create a `.env` file in the `backend` directory
- Add your OpenAI API key as shown above

4. **Run the application**
```bash
python app.py
```

5. **Access the application**
- Open your web browser
- Navigate to the URL shown in the terminal (typically http://127.0.0.1:7860)

## 💻 Usage

1. Enter your destination
2. Specify the number of days for your trip
3. Set your budget
4. Add any specific preferences (optional)
5. Or provide a custom request (optional)
6. Click "Plan My Trip"
7. Get your personalized travel itinerary!

## 🤖 How it Works

1. **Information Retrieval**: When you input a destination, the system fetches relevant travel information from various sources.
2. **RAG Processing**: The retrieved information is processed and stored in a vector database (ChromaDB).
3. **Context-Aware Generation**: The system combines the retrieved information with your specific requirements to generate a personalized itinerary using GPT-4.
4. **Response**: You receive a detailed, day-by-day itinerary that includes:
   - Daily activities
   - Food recommendations
   - Cultural highlights
   - Budget considerations

## 📝 Notes

- Ensure you have a stable internet connection as the application needs to fetch travel information and communicate with OpenAI's API.
- The quality of the generated itinerary depends on the available information for your destination.
- API usage may incur costs depending on your OpenAI plan.