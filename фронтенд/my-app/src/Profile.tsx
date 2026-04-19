import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

interface ProfileProps {
  userEmail?: string;
}

const profileStyles: React.CSSProperties = {
  padding: '20px',
  textAlign: 'center'
};

const avatarStyles: React.CSSProperties = {
  width: '120px',
  height: '120px',
  borderRadius: '50%',
  background: '#e0e0e0',
  display: 'flex',
  alignItems: 'center',
  justifyContent: 'center',
  fontSize: '48px',
  margin: '0 auto 20px'
};

const infoCardStyles: React.CSSProperties = {
  background: 'white',
  borderRadius: '16px',
  padding: '20px',
  marginBottom: '16px',
  boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
  textAlign: 'left'
};

const labelStyles: React.CSSProperties = {
  fontSize: '14px',
  color: '#666',
  marginBottom: '4px'
};

const valueStyles: React.CSSProperties = {
  fontSize: '18px',
  fontWeight: '500',
  marginBottom: '12px'
};

const logoutBtnStyles: React.CSSProperties = {
  background: '#ff4444',
  color: 'white',
  border: 'none',
  padding: '12px 24px',
  borderRadius: '8px',
  fontSize: '16px',
  cursor: 'pointer',
  width: '100%',
  marginTop: '16px',
  transition: 'transform 0.2s'
};

const Profile: React.FC<ProfileProps> = ({ userEmail }) => {
  const navigate = useNavigate();
  const [likedCount, setLikedCount] = useState(0);
  const [activeChats, setActiveChats] = useState(0);
  const [currentUser, setCurrentUser] = useState<any>(null);

  useEffect(() => {
    if (!userEmail) return;

    // Получаем данные пользователя
    const users = localStorage.getItem('users');
    if (users) {
      const allUsers = JSON.parse(users);
      const user = allUsers[userEmail];
      setCurrentUser(user);
      
      if (user && user.likedPets) {
        setLikedCount(Object.keys(user.likedPets).length);
      }
    }
    
    // Подсчет активных чатов пользователя
    let chats = 0;
    for (let i = 0; i < localStorage.length; i++) {
      const key = localStorage.key(i);
      if (key === `chats_${userEmail}`) {
        const chatsData = JSON.parse(localStorage.getItem(key) || '{}');
        chats = Object.keys(chatsData).length;
      }
    }
    setActiveChats(chats);
  }, [userEmail]);

  const handleLogout = () => {
    const confirmLogout = window.confirm('Вы уверены, что хотите выйти?');
    
    if (confirmLogout) {
      // Удаляем только сессию, данные пользователя сохраняются
      localStorage.removeItem('currentSession');
      navigate('/');
    }
  };

  if (!currentUser) return <div>Загрузка...</div>;

  return (
    <div style={profileStyles}>
      <div style={avatarStyles}>
        🐾
      </div>
      <h2>{currentUser.name}</h2>
      <p style={{ color: '#666', marginBottom: '24px' }}>{currentUser.email}</p>
      
      <div style={infoCardStyles}>
        <div style={labelStyles}>📱 Телефон</div>
        <div style={valueStyles}>+7 (999) 123-45-67</div>
        
        <div style={labelStyles}>📍 Город</div>
        <div style={valueStyles}>Москва</div>
        
        <div style={labelStyles}>🐕 Любимые животные</div>
        <div style={valueStyles}>Собаки, Кошки, Хомяки</div>
        
        <div style={labelStyles}>📝 О себе</div>
        <div style={valueStyles}>Люблю животных и ищу нового друга для своей семьи! 🐶🐱</div>
      </div>
      
      <div style={infoCardStyles}>
        <div style={labelStyles}>📊 Статистика</div>
        <div style={valueStyles}>✅ Лайкнуто питомцев: {likedCount}</div>
        <div style={valueStyles}>💬 Активных чатов: {activeChats}</div>
        <div style={valueStyles}>📅 Дата регистрации: {new Date(currentUser.registeredAt).toLocaleDateString()}</div>
      </div>
      
      <button 
        style={logoutBtnStyles}
        onClick={handleLogout}
        onMouseEnter={(e) => e.currentTarget.style.transform = 'scale(1.02)'}
        onMouseLeave={(e) => e.currentTarget.style.transform = 'scale(1)'}
      >
        🚪 Выйти
      </button>
    </div>
  );
};

export default Profile;