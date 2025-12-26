import React, { useState, FormEvent, useRef, useEffect } from 'react';
import './Chat.css';

// Define the structure of a message
interface Message {
  type: 'user' | 'bot' | 'loading';
  content: any; // Can be string or a structured object for bot messages
}

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messageListRef = useRef<HTMLDivElement>(null);

  // Automatically scroll to the bottom when new messages are added
  useEffect(() => {
    if (messageListRef.current) {
      messageListRef.current.scrollTop = messageListRef.current.scrollHeight;
    }
  }, [messages]);
  
  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage: Message = { type: 'user', content: input };
    setMessages(prev => [...prev, userMessage, { type: 'loading', content: 'Analyzing...' }]);
    setIsLoading(true);
    const urlToAnalyze = input;
    setInput('');

    try {
      const response = await fetch('http://127.0.0.1:8000/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: urlToAnalyze }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Analysis failed. Please check the URL and try again.');
      }

      const data = await response.json();
      
      setMessages(prev => {
        const newMessages = prev.filter(msg => msg.type !== 'loading');
        return [...newMessages, { type: 'bot', content: data }];
      });

    } catch (error: any) {
      const errorMessage = {
        title: "Error",
        summary: error.message || "An unexpected error occurred.",
        sentiment: "error",
        confidence: 0
      };
      setMessages(prev => {
        const newMessages = prev.filter(msg => msg.type !== 'loading');
        return [...newMessages, { type: 'bot', content: errorMessage }];
      });
    } finally {
      setIsLoading(false);
    }
  };

  const renderMessageContent = (message: Message) => {
    if (message.type === 'bot') {
      return (
        <div>
          <div className="title">{message.content.title}</div>
          <div className="summary">{message.content.summary}</div>
          <div className="sentiment">
            Sentiment: {message.content.sentiment} (Confidence: {Math.round(message.content.confidence * 100)}%)
          </div>
        </div>
      );
    }
    return message.content;
  };

  return (
    <div className="chat-container">
      <header className="chat-header">
        <h1>News Analysis Chatbot</h1>
      </header>
      <div className="message-list" ref={messageListRef}>
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.type}`}>
            {renderMessageContent(msg)}
          </div>
        ))}
      </div>
      <form className="input-form" onSubmit={handleSubmit}>
        <input
          type="url"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Enter a news article URL..."
          aria-label="News article URL"
          disabled={isLoading}
        />
        <button type="submit" disabled={isLoading}>
          {isLoading ? '...' : 'Send'}
        </button>
      </form>
    </div>
  );
}

export default App;
