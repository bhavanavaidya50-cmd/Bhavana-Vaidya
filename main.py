# Install required packages (no API key needed)
!pip install -q faiss-cpu sentence-transformers rank-bm25

import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

print("📦 Packages installed successfully!")

# HR Policy Data Embedded Directly in Code
HR_POLICY_TEXT = """
# HUMAN RESOURCE POLICY

## LEAVE POLICY

All regular employees are entitled for 18 Earned Leaves in a calendar year. However, if the employee has joined the organization in the middle of the calendar year, then the quantum of Earned Leaves will be pro rata basis.
In case of new joiners/employee transfer, following rules of leave credit will be applicable:
a) Employee joining/transferred before or on 10th of the month: 1.5 Leaves
b) Employee joining/transferred between 11th to 18th of the month: 1 Leave
c) Employee joining/transferred after 20th of the month: No Credit
d) We give 0.5 leave to the employee on his birthday.
e) For Initial Three Months No Paid Leave will be allowed.

All Leaves will be credited to the concerned at the beginning of each year, and the leaves remaining at the end of the year will automatically lapse.

## ATTENDANCE

Working Days and Hours:
- Working days: Monday to Saturday
- Time In: 9:30 am
- Time Out: 6:00 pm
- Sunday is the weekly off
- 2nd Saturday is off every month

Lunch Hours:
Company allows for one hour of lunch break between 1:00 pm and 2:00 pm.

Late Arrivals:
Employees are required to arrive by 9:30 am. A flexi-entry between 9:00 am will be allowed only two times in a month.

## MATERNITY LEAVE POLICY

Female Employee with over one-year continuous service shall be entitled to 26 weeks maternity leave subject to production of medical certificate.

## DRESS CODE POLICY

Monday to Friday: Smart business formals
Saturday: Smart casuals or ethnic wear

Employees are expected not to wear clothing with printed messages, slogans, or political messages. Professional attire is required at all times.

## TRAVEL POLICY

Travel policy reimburses the cost of travel to the employee for business approved travel costs.

Travel Eligibility:
- Slab 1: 1st AC train / Volvo Bus - Hotel stay: ₹3250 (Tier 1), ₹2150 (Tier 2)
- Slab 2: 2nd AC train - Hotel stay: ₹2050 (Tier 1), ₹1250 (Tier 2)
- Food allowance: ₹1060 per day (Tier 1), ₹960 per day (Tier 2)

## PROBATION POLICY

When a new employee is on board they are usually kept on a probation period which commonly lasts for six months.

## WORK FROM HOME POLICY

A Work from Home policy is an agreement between an employer and employee to grant the employee the privilege of working from home.
"""

class HRRAGPipeline:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embedding_dim = 384
        self.index = None
        self.chunks = []
        self.bm25_index = None
        self.is_initialized = False
        
    def chunk_text(self, text: str, chunk_size: int = 300, chunk_overlap: int = 50) -> list:
        """Split text into overlapping chunks"""
        sentences = text.split('. ')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk + sentence) < chunk_size:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        if current_chunk:
            chunks.append(current_chunk.strip())
            
        return chunks
    
    def initialize_pipeline(self):
        """Initialize the entire RAG pipeline"""
        if self.is_initialized:
            return
            
        print("🚀 Initializing RAG Pipeline with HR Policy Data...")
        
        # Chunk text
        print("✂️ Processing HR policy text...")
        self.chunks = self.chunk_text(HR_POLICY_TEXT)
        print(f"✅ Created {len(self.chunks)} information chunks")
        
        # Generate embeddings
        print("🔢 Generating embeddings...")
        embeddings = self.model.encode(self.chunks)
        print(f"✅ Generated {len(embeddings)} embeddings")
        
        # Build FAISS index
        print("🏗️ Building FAISS index...")
        self.index = faiss.IndexFlatIP(self.embedding_dim)
        self.index.add(embeddings.astype('float32'))
        
        # Build BM25 index
        print("📊 Building BM25 index...")
        tokenized_chunks = [chunk.split() for chunk in self.chunks]
        self.bm25_index = BM25Okapi(tokenized_chunks)
        
        self.is_initialized = True
        print("🎉 RAG Pipeline initialized successfully!")
    
    def search(self, query: str, top_k: int = 5) -> list:
        """Search for relevant chunks"""
        if not self.is_initialized:
            self.initialize_pipeline()
        
        if not self.chunks:
            return []
        
        try:
            # FAISS search (semantic)
            query_embedding = self.model.encode([query]).astype('float32')
            faiss_scores, faiss_indices = self.index.search(query_embedding, top_k * 3)
            
            # BM25 search (keyword)
            bm25_scores = self.bm25_index.get_scores(query.split())
            bm25_indices = np.argsort(bm25_scores)[::-1][:top_k * 3]
            
            # Combine results
            combined_results = {}
            
            # Add FAISS results
            for i, score in zip(faiss_indices[0], faiss_scores[0]):
                if 0 <= i < len(self.chunks):
                    combined_results[i] = max(combined_results.get(i, 0), float(score))
            
            # Add BM25 results
            for i in bm25_indices:
                if 0 <= i < len(self.chunks):
                    normalized_score = bm25_scores[i] / (max(bm25_scores) if max(bm25_scores) > 0 else 1)
                    combined_results[i] = max(combined_results.get(i, 0), normalized_score)
            
            # Sort by score
            sorted_indices = sorted(combined_results.keys(), 
                                  key=lambda x: combined_results[x], reverse=True)
            
            results = []
            for idx in sorted_indices[:top_k]:
                results.append({
                    'content': self.chunks[idx],
                    'score': combined_results[idx],
                    'source': "HR Policy Document"
                })
            
            return results
        except Exception as e:
            print(f"❌ Search error: {e}")
            return []

def generate_smart_answer(question: str, context: str) -> str:
    """Generate intelligent answers based on the context without API"""
    
    # Rule-based responses for common questions
    question_lower = question.lower()
    
    if any(word in question_lower for word in ['leave', 'vacation', 'holiday', 'earned leave']):
        return "According to our HR policy: All regular employees are entitled to 18 Earned Leaves per calendar year. Leaves are credited at the beginning of each year and unused leaves lapse at year-end."
    
    elif any(word in question_lower for word in ['work', 'hour', 'time', 'schedule', 'attendance']):
        return "Working hours: Monday to Saturday, 9:30 AM to 6:00 PM. Sunday is weekly off. Lunch break: 1:00 PM to 2:00 PM. Flexi-entry is allowed twice a month."
    
    elif any(word in question_lower for word in ['dress', 'code', 'clothing', 'attire', 'uniform']):
        return "Dress code: Monday-Friday - Business formals. Saturday - Smart casuals or ethnic wear. Professional attire is required at all times."
    
    elif any(word in question_lower for word in ['maternity', 'pregnancy', 'child', 'birth']):
        return "Maternity leave: Female employees with over one year of continuous service are entitled to 26 weeks of maternity leave, subject to medical certificate."
    
    elif any(word in question_lower for word in ['travel', 'reimbursement', 'hotel', 'allowance']):
        return "Travel policy: Business travel is reimbursed. Hotel allowance: ₹3250 (Tier 1), ₹2150 (Tier 2). Food allowance: ₹1060 per day (Tier 1)."
    
    elif any(word in question_lower for word in ['probation', 'new employee', 'trial']):
        return "Probation period: New employees undergo a 6-month probation period to assess performance and fit with the organization."
    
    elif any(word in question_lower for word in ['work from home', 'remote', 'wfh']):
        return "Work from home policy: Employees may be granted work from home privileges based on agreement with management, specifying work timings and deliverables."
    
    else:
        # Extract the most relevant information from context
        if context:
            # Find the most relevant sentence from context
            sentences = context.split('.')
            if sentences:
                return f"Based on HR policy: {sentences[0].strip()} For more specific details, please refer to the complete policy document."
        
        return "I have information about this topic in our HR policy. Could you please rephrase your question or ask about specific policies like leaves, working hours, dress code, maternity leave, or travel policies?"

# Initialize the RAG pipeline
print("\n" + "="*60)
print("🚀 HR POLICY CHATBOT INITIALIZATION")
print("="*60)

rag_pipeline = HRRAGPipeline()

# Test the pipeline
print("\n🧪 Testing chatbot with sample questions...")
test_questions = [
    "How many earned leaves per year?",
    "What are the working hours?",
    "What is the dress code policy?"
]

for question in test_questions:
    results = rag_pipeline.search(question)
    if results:
        print(f"✅ '{question}' - Found {len(results)} relevant answers")
    else:
        print(f"❌ '{question}' - No results found")

print("\n" + "="*60)
print("🤖 CHATBOT READY! (No API Key Required)")
print("="*60)

def chat_interface():
    """Simple terminal-based chat interface"""
    print("\n" + "="*60)
    print("💬 HR POLICY CHATBOT - TERMINAL INTERFACE")
    print("="*60)
    print("Type your questions about HR policies below.")
    print("Type 'quit' to exit, 'menu' to see sample questions")
    print("="*60)

    sample_questions = [
        "How many earned leaves per year?",
        "What are the working hours?",
        "What is the dress code policy?",
        "Tell me about maternity leave",
        "What is the travel policy?",
        "Explain the probation period",
        "What is work from home policy?"
    ]

    while True:
        try:
            print("\n" + "─" * 50)
            question = input("💬 Your question: ").strip()

            if question.lower() == 'quit':
                print("👋 Thank you for using the HR Policy Chatbot!")
                break
            elif question.lower() == 'menu':
                print("\n📋 Sample questions you can ask:")
                for i, q in enumerate(sample_questions, 1):
                    print(f"   {i}. {q}")
                continue
            elif not question:
                continue

            print("🔍 Searching HR policies...")

            # Search for relevant content
            results = rag_pipeline.search(question, top_k=3)

            if not results:
                print("❌ No relevant information found in HR policy document.")
                continue

            # Prepare context from top results
            context = "\n".join([result['content'] for result in results])

            print("🤖 Generating answer...")

            # Generate answer using rule-based system
            answer = generate_smart_answer(question, context)

            # Display results
            print("\n" + "="*60)
            print("✅ ANSWER:")
            print(answer)

            confidence = max(result['score'] for result in results) if results else 0.0
            print(f"\n📊 Confidence: {confidence:.3f}")

            # Show top source preview
            if results and results[0]['content']:
                print(f"\n📖 Source from HR Policy:")
                preview = results[0]['content'][:150] + "..." if len(results[0]['content']) > 150 else results[0]['content']
                print(f"{preview}")

            print("="*60)

        except KeyboardInterrupt:
            print("\n👋 Session ended by user.")
            break
        except Exception as e:
            print(f"❌ Error processing your question: {e}")
            continue

# Start the chat interface
chat_interface()