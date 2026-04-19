// Chat.tsx
import React, { useState, useEffect, useRef } from 'react';
import type { LikedPet, Message } from './types';

interface ChatProps {
  selectedPet: LikedPet | null;
  onClose: () => void;
  userEmail?: string;
}

const chatContainerStyles: React.CSSProperties = {
  position: 'fixed',
  bottom: '20px',
  right: '20px',
  width: '350px',
  height: '500px',
  background: 'white',
  borderRadius: '16px',
  boxShadow: '0 4px 20px rgba(0,0,0,0.2)',
  display: 'flex',
  flexDirection: 'column',
  overflow: 'hidden',
  zIndex: 1000
};

const chatHeaderStyles: React.CSSProperties = {
  padding: '12px 16px',
  background: '#4caf50',
  color: 'white',
  display: 'flex',
  justifyContent: 'space-between',
  alignItems: 'center'
};

const messagesContainerStyles: React.CSSProperties = {
  flex: 1,
  overflowY: 'auto',
  padding: '16px',
  display: 'flex',
  flexDirection: 'column',
  gap: '8px'
};

const messageUserStyles: React.CSSProperties = {
  alignSelf: 'flex-end',
  background: '#e3f2fd',
  padding: '8px 12px',
  borderRadius: '16px',
  maxWidth: '80%',
  fontSize: '14px'
};

const messagePetStyles: React.CSSProperties = {
  alignSelf: 'flex-start',
  background: '#f5f5f5',
  padding: '8px 12px',
  borderRadius: '16px',
  maxWidth: '80%',
  fontSize: '14px'
};

const inputContainerStyles: React.CSSProperties = {
  padding: '12px',
  borderTop: '1px solid #ddd',
  display: 'flex',
  gap: '8px'
};

const inputStyles: React.CSSProperties = {
  flex: 1,
  padding: '8px 12px',
  border: '1px solid #ddd',
  borderRadius: '20px',
  outline: 'none'
};

const sendBtnStyles: React.CSSProperties = {
  background: '#4caf50',
  border: 'none',
  padding: '8px 16px',
  borderRadius: '20px',
  color: 'white',
  cursor: 'pointer'
};

const closeBtnStyles: React.CSSProperties = {
  background: 'none',
  border: 'none',
  color: 'white',
  fontSize: '20px',
  cursor: 'pointer'
};

const Chat: React.FC<ChatProps> = ({ selectedPet, onClose, userEmail }) => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputText, setInputText] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (selectedPet && userEmail) {
      loadMessages();
    }
  }, [selectedPet, userEmail]);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const loadMessages = () => {
    const users = localStorage.getItem('users');
    if (users && userEmail) {
      const allUsers = JSON.parse(users);
      const user = allUsers[userEmail];
      
      if (user && user.chats && user.chats[selectedPet!.id]) {
        setMessages(user.chats[selectedPet!.id]);
      } else {
        const welcomeMessage: Message = {
          id: Date.now().toString(),
          petId: selectedPet!.id,
          text: `Привет! Я ${selectedPet?.pet_name}! Расскажи, почему ты меня лайкнул(а)? 🐾`,
          sender: 'pet',
          timestamp: new Date().toISOString()
        };
        setMessages([welcomeMessage]);
        saveMessages([welcomeMessage]);
      }
    }
  };

  const saveMessages = (msgs: Message[]) => {
    if (!userEmail || !selectedPet) return;
    
    const users = localStorage.getItem('users');
    if (users) {
      const allUsers = JSON.parse(users);
      if (!allUsers[userEmail].chats) {
        allUsers[userEmail].chats = {};
      }
      allUsers[userEmail].chats[selectedPet.id] = msgs;
      localStorage.setItem('users', JSON.stringify(allUsers));
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const sendMessage = () => {
    if (!inputText.trim() || !selectedPet) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      petId: selectedPet.id,
      text: inputText,
      sender: 'user',
      timestamp: new Date().toISOString()
    };

    const newMessages = [...messages, userMessage];
    setMessages(newMessages);
    saveMessages(newMessages);
    setInputText('');

    setTimeout(() => {
      autoReply(newMessages);
    }, 1000);
  };

  const autoReply = (currentMessages: Message[]) => {
    const replies = [
      `Спасибо, что интересуешься мной! `,
      `Я очень рад(а) нашему знакомству! 🐶`,
      `*виляет хвостом* Ты мне тоже очень нравишься! ❤️`,
      `Расскажи о себе побольше! 🐾`,
      `Когда мы сможем встретиться? 🏠`,
      `Ты такой добрый(ая)! `
    ];
    const randomReply = replies[Math.floor(Math.random() * replies.length)];

    const petMessage: Message = {
      id: Date.now().toString(),
      petId: selectedPet!.id,
      text: randomReply,
      sender: 'pet',
      timestamp: new Date().toISOString()
    };

    const newMessages = [...currentMessages, petMessage];
    setMessages(newMessages);
    saveMessages(newMessages);
  };

  if (!selectedPet) return null;

  return (
    <div style={chatContainerStyles}>
      <div style={chatHeaderStyles}>
        <div>
          <strong>💬 Чат с {selectedPet.pet_name}</strong>
          <div style={{ fontSize: '12px' }}>{selectedPet.animal}, {selectedPet.age}</div>
        </div>
        <button style={closeBtnStyles} onClick={onClose}>✖</button>
      </div>
      
      <div style={messagesContainerStyles}>
        {messages.map((msg) => (
          <div 
            key={msg.id} 
            style={msg.sender === 'user' ? messageUserStyles : messagePetStyles}
          >
            <strong>{msg.sender === 'user' ? 'Вы' : selectedPet.pet_name}:</strong> {msg.text}
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>
      
      <div style={inputContainerStyles}>
        <input
          type="text"
          style={inputStyles}
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
          placeholder="Напишите сообщение..."
        />
        <button style={sendBtnStyles} onClick={sendMessage}>
          📤
        </button>
      </div>
    </div>
  );
};

export default Chat;