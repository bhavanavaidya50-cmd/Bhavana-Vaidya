from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os
from dotenv import load_dotenv
from rag_pipeline import rag_pipeline

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize Groq client
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

def generate_answer(question: str, context: str) -> str:
    """Generate answer using Groq LLM"""
    try:
        prompt = f"""You are an HR assistant. Based EXCLUSIVELY on the following context from the HR policy document, answer the user's question accurately and concisely.

CONTEXT:
{context}

QUESTION: {question}

IMPORTANT INSTRUCTIONS:
- Answer ONLY using information from the context provided
- Be specific and accurate
- If the context doesn't contain relevant information, say "I don't have information about this in the HR policy document."
- Keep answers concise but complete
- Reference specific policy details when available

ANSWER:"""
        
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama3-8b-8192",
            temperature=0.1,
            max_tokens=500
        )
        
        return chat_completion.choices[0].message.content.strip()
        
    except Exception as e:
        return f"❌ Error generating answer: {str(e)}"

@app.route('/')
def serve_frontend():
    """Serve the HTML frontend"""
    return send_from_directory('static', 'index.html')

@app.route('/query', methods=['POST'])
def query_hr_policy():
    """Handle HR policy queries"""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                'answer': 'Please provide a question about HR policies.',
                'sources': [],
                'confidence': 0.0
            })
        
        print(f"🔍 Processing question: {question}")
        
        # Search for relevant content
        results = rag_pipeline.search(question, top_k=3)
        
        if not results:
            return jsonify({
                'answer': "I don't have information about this in the HR policy document.",
                'sources': [],
                'confidence': 0.0
            })
        
        # Prepare context from top results
        context = "\n---\n".join([f"[Source {i+1}, Score: {result['score']:.3f}]\n{result['content']}" 
                                for i, result in enumerate(results)])
        
        # Generate answer
        answer = generate_answer(question, context)
        
        # Prepare sources for response
        sources = [{
            'content': result['content'][:200] + "..." if len(result['content']) > 200 else result['content'],
            'score': round(result['score'], 3)
        } for result in results]
        
        confidence = max(result['score'] for result in results) if results else 0.0
        
        response = {
            'answer': answer,
            'sources': sources,
            'confidence': round(confidence, 3)
        }
        
        print(f"✅ Response generated with confidence: {confidence}")
        return jsonify(response)
        
    except Exception as e:
        print(f"❌ Error processing query: {e}")
        return jsonify({
            'answer': "Sorry, I encountered an error while processing your question.",
            'sources': [],
            'confidence': 0.0
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'HR Policy Chatbot API',
        'initialized': rag_pipeline.is_initialized
    })

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 8000))
    print(f"🚀 Starting HR Policy Chatbot on port {port}...")
    app.run(host='0.0.0.0', port=port, debug=True)