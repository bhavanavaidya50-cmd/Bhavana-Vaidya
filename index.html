<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HR RAG Chatbot</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/feather-icons/dist/feather.min.js"></script>
    <style>
        .chat-container {
            height: calc(100vh - 200px);
        }
        .message-bubble {
            max-width: 80%;
        }
        .typing-indicator::after {
            content: '...';
            animation: typing 1.5s infinite;
        }
        @keyframes typing {
            0% { content: '.'; }
            33% { content: '..'; }
            66% { content: '...'; }
        }
    </style>
</head>
<body class="bg-gray-50">
    <!-- Hero Section -->
    <div class="bg-gradient-to-r from-blue-600 to-indigo-700 text-white py-16 px-4 sm:px-6 lg:px-8">
        <div class="max-w-7xl mx-auto text-center" data-aos="fade-up">
            <h1 class="text-4xl font-extrabold tracking-tight sm:text-5xl lg:text-6xl">
                HR Policy Assistant
            </h1>
            <p class="mt-6 text-xl max-w-3xl mx-auto">
                Get instant answers to your HR policy questions with our AI-powered chatbot
            </p>
        </div>
    </div>

    <!-- Main Chat Interface -->
    <div class="max-w-4xl mx-auto px-4 py-8">
        <div class="bg-white rounded-xl shadow-lg overflow-hidden">
            <!-- Chat Header -->
            <div class="bg-indigo-600 text-white px-6 py-4 flex items-center">
                <div class="w-10 h-10 rounded-full bg-indigo-500 flex items-center justify-center mr-3">
                    <i data-feather="message-square" class="w-5 h-5"></i>
                </div>
                <div>
                    <h2 class="font-semibold text-lg">HR Policy Bot</h2>
                    <p class="text-indigo-100 text-sm">Ask me anything about company policies</p>
                </div>
                <div class="ml-auto flex space-x-2">
                    <button onclick="clearChat()" class="p-2 rounded-full hover:bg-indigo-500 transition">
                        <i data-feather="refresh-cw" class="w-4 h-4"></i>
                    </button>
                </div>
            </div>

            <!-- Chat Messages -->
            <div id="chat-messages" class="chat-container overflow-y-auto p-4 space-y-4">
                <!-- Welcome Message -->
                <div class="flex justify-start">
                    <div class="message-bubble bg-gray-100 rounded-2xl px-4 py-3">
                        <p class="font-medium text-gray-800">Hello! I'm your HR policy assistant. I can help answer questions about:</p>
                        <ul class="list-disc pl-5 mt-2 space-y-1">
                            <li>Leave policies and earned leaves</li>
                            <li>Working hours and attendance</li>
                            <li>Code of conduct and dress code</li>
                            <li>Maternity and paternity leave</li>
                            <li>Travel policies and reimbursement</li>
                        </ul>
                        <p class="mt-2 text-gray-600">What would you like to know about our HR policies?</p>
                    </div>
                </div>
            </div>

            <!-- Input Area -->
            <div class="border-t border-gray-200 p-4 bg-gray-50">
                <div class="flex items-center">
                    <input 
                        id="user-input"
                        type="text" 
                        placeholder="Type your HR question here..." 
                        class="flex-1 px-4 py-3 rounded-full border border-gray-300 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                        onkeypress="handleKeyPress(event)"
                    >
                    <button id="send-btn" onclick="sendMessage()" class="ml-3 bg-indigo-600 text-white p-3 rounded-full hover:bg-indigo-700 transition">
                        <i data-feather="send" class="w-5 h-5"></i>
                    </button>
                </div>
                <div class="mt-3 flex space-x-2 overflow-x-auto">
                    <button onclick="sendSampleQuestion('How many earned leaves per year?')" class="text-xs bg-gray-200 hover:bg-gray-300 text-gray-800 px-3 py-1 rounded-full transition whitespace-nowrap">
                        Earned leaves policy
                    </button>
                    <button onclick="sendSampleQuestion('What are the working hours?')" class="text-xs bg-gray-200 hover:bg-gray-300 text-gray-800 px-3 py-1 rounded-full transition whitespace-nowrap">
                        Working hours
                    </button>
                    <button onclick="sendSampleQuestion('What is the dress code policy?')" class="text-xs bg-gray-200 hover:bg-gray-300 text-gray-800 px-3 py-1 rounded-full transition whitespace-nowrap">
                        Dress code
                    </button>
                    <button onclick="sendSampleQuestion('Maternity leave policy')" class="text-xs bg-gray-200 hover:bg-gray-300 text-gray-800 px-3 py-1 rounded-full transition whitespace-nowrap">
                        Maternity leave
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script>
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true
        });
        feather.replace();

        const API_ENDPOINT = 'http://localhost:8000/query';
        
        function handleKeyPress(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        }
        
        function sendSampleQuestion(question) {
            document.getElementById('user-input').value = question;
            sendMessage();
        }
        
        function clearChat() {
            const chatContainer = document.getElementById('chat-messages');
            chatContainer.innerHTML = `
                <div class="flex justify-start">
                    <div class="message-bubble bg-gray-100 rounded-2xl px-4 py-3">
                        <p class="font-medium text-gray-800">Chat cleared! Ask me anything about HR policies.</p>
                    </div>
                </div>
            `;
        }
        
        function sendMessage() {
            const input = document.getElementById('user-input');
            const message = input.value.trim();
            
            if (!message) return;
            
            // Add user message to chat
            addMessage(message, 'user');
            input.value = '';
            
            // Show typing indicator
            const typingId = showTypingIndicator();
            
            // Call backend API
            fetch(API_ENDPOINT, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ question: message })
            })
            .then(response => response.json())
            .then(data => {
                removeTypingIndicator(typingId);
                addMessage(data.answer, 'bot', data.confidence);
                
                // Show sources if available
                if (data.sources && data.sources.length > 0) {
                    setTimeout(() => {
                        showSources(data.sources);
                    }, 100);
                }
            })
            .catch(error => {
                removeTypingIndicator(typingId);
                addMessage("Sorry, I'm having trouble connecting to the HR knowledge base. Make sure the backend server is running on port 8000.", 'bot');
                console.error('Error:', error);
            });
        }
        
        function addMessage(text, sender, confidence = null) {
            const chatContainer = document.getElementById('chat-messages');
            
            const messageDiv = document.createElement('div');
            messageDiv.className = `flex justify-${sender === 'user' ? 'end' : 'start'}`;
            
            let messageContent = `
                <div class="message-bubble ${sender === 'user' ? 'bg-indigo-600 text-white' : 'bg-gray-100 text-gray-800'} rounded-2xl px-4 py-3">
                    <p>${text}</p>
            `;
            
            if (confidence && sender === 'bot') {
                const confidenceColor = confidence > 0.7 ? 'text-green-600' : confidence > 0.4 ? 'text-orange-600' : 'text-red-600';
                messageContent += `
                    <div class="mt-2 flex items-center text-xs ${confidenceColor}">
                        <i data-feather="bar-chart-2" class="w-3 h-3 mr-1"></i>
                        <span>Confidence: ${(confidence * 100).toFixed(1)}%</span>
                    </div>
                `;
            }
            
            messageContent += `</div>`;
            messageDiv.innerHTML = messageContent;
            
            chatContainer.appendChild(messageDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            
            // Re-initialize feather icons for new elements
            feather.replace();
        }
        
        function showSources(sources) {
            const chatContainer = document.getElementById('chat-messages');
            
            const sourcesDiv = document.createElement('div');
            sourcesDiv.className = 'flex justify-start';
            sourcesDiv.innerHTML = `
                <div class="message-bubble bg-blue-50 rounded-2xl px-4 py-3 max-w-full">
                    <div class="flex items-center text-blue-700 mb-2">
                        <i data-feather="file-text" class="w-4 h-4 mr-2"></i>
                        <span class="font-medium">Sources Found:</span>
                    </div>
                    <div class="space-y-2">
                        ${sources.map((source, index) => `
                            <div class="text-sm border-l-2 border-blue-300 pl-2">
                                <div class="flex justify-between items-center">
                                    <span class="font-medium">Source ${index + 1}</span>
                                    <span class="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">Score: ${source.score}</span>
                                </div>
                                <p class="text-gray-600 mt-1">${source.content}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            
            chatContainer.appendChild(sourcesDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            feather.replace();
        }
        
        function showTypingIndicator() {
            const chatContainer = document.getElementById('chat-messages');
            const typingId = 'typing-' + Date.now();
            
            const typingDiv = document.createElement('div');
            typingDiv.className = 'flex justify-start';
            typingDiv.id = typingId;
            typingDiv.innerHTML = `
                <div class="message-bubble bg-gray-100 rounded-2xl px-4 py-3">
                    <div class="typing-indicator text-gray-500">Searching HR policies</div>
                </div>
            `;
            
            chatContainer.appendChild(typingDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            
            return typingId;
        }
        
        function removeTypingIndicator(id) {
            const typingElement = document.getElementById(id);
            if (typingElement) {
                typingElement.remove();
            }
        }
    </script>
</body>
</html>