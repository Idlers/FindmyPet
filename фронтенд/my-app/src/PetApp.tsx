import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import Header from './Header';
import Viewer from './Viewer';
import Profile from './Profile';
import Liked from './Liked';
import Chat from './Chat';
import type { Pet, LikedPet } from './types';
import infoData from './JSON/info.json';

const appStyles: React.CSSProperties = {
  maxWidth: '600px',
  margin: '0 auto',
  background: '#f5f5f5',
  minHeight: '100vh'
};

const contentStyles: React.CSSProperties = {
  paddingBottom: '20px'
};

const PetApp: React.FC = () => {
  const navigate = useNavigate();
  const [pets, setPets] = useState<Pet[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [activeTab, setActiveTab] = useState<'viewer' | 'profile' | 'chat' | 'liked'>('viewer');
  const [selectedPetForChat, setSelectedPetForChat] = useState<LikedPet | null>(null);
  const [refreshLiked, setRefreshLiked] = useState(0);
  const [currentUser, setCurrentUser] = useState<any>(null);

  useEffect(() => {
    // Проверяем сессию
    const session = localStorage.getItem('currentSession');
    if (!session) {
      navigate('/');
      return;
    }

    const sessionData = JSON.parse(session);
    const now = Date.now();
    if (now - sessionData.timestamp > 3600000) { // Сессия истекла (1 час)
      localStorage.removeItem('currentSession');
      navigate('/');
      return;
    }

    // Загружаем данные пользователя
    const users = localStorage.getItem('users');
    if (users) {
      const allUsers = JSON.parse(users);
      const user = allUsers[sessionData.email];
      if (user) {
        setCurrentUser(user);
      }
    }

    // Загружаем питомцев из info.json
    const petsArray = Object.entries(infoData).map(([id, data]) => ({
      id,
      ...data
    } as Pet));
    setPets(petsArray);
  }, [navigate]);

  const currentPet = pets[currentIndex];

  const handleLike = async (pet: Pet) => {
    if (!currentUser) return;

    // Получаем всех пользователей
    const users = localStorage.getItem('users');
    const allUsers = users ? JSON.parse(users) : {};
    
    // Сохраняем лайкнутого питомца в данные пользователя
    const likedPet: LikedPet = {
      ...pet,
      liked_at: new Date().toISOString()
    };
    
    if (!allUsers[currentUser.email].likedPets) {
      allUsers[currentUser.email].likedPets = {};
    }
    
    allUsers[currentUser.email].likedPets[pet.id] = likedPet;
    localStorage.setItem('users', JSON.stringify(allUsers));
    
    // Обновляем текущего пользователя
    setCurrentUser(allUsers[currentUser.email]);
    setRefreshLiked(prev => prev + 1);
    console.log('Анкета сохранена для пользователя!', likedPet);
  };

  const handleNext = () => {
    if (currentIndex < pets.length - 1) {
      setCurrentIndex(currentIndex + 1);
    } else {
      alert('Вы посмотрели всех питомцев! Загляните в "Лайкнутые", чтобы начать чат.');
      setCurrentIndex(0);
    }
  };

  const handleChatOpen = (pet: LikedPet) => {
    setSelectedPetForChat(pet);
  };

  const handleChatClose = () => {
    setSelectedPetForChat(null);
  };

  const renderContent = () => {
    switch (activeTab) {
      case 'profile':
        return <Profile userEmail={currentUser?.email} />;
      case 'liked':
        return <Liked onChatOpen={handleChatOpen} refreshTrigger={refreshLiked} userEmail={currentUser?.email} />;
      case 'chat':
        return (
          <div style={{ textAlign: 'center', padding: '40px', color: '#666' }}>
            <div style={{ fontSize: '48px', marginBottom: '16px' }}>💬</div>
            <p>Выберите питомца из списка "Лайкнутые", чтобы начать чат</p>
          </div>
        );
      case 'viewer':
        return currentPet ? (
          <Viewer pet={currentPet} onNext={handleNext} onLike={handleLike} />
        ) : (
          <div style={{ textAlign: 'center', padding: '40px' }}>Загрузка...</div>
        );
      default:
        return null;
    }
  };

  if (!pets.length || !currentUser) {
    return <div style={{ textAlign: 'center', padding: '40px' }}>Загрузка...</div>;
  }

  return (
    <div style={appStyles}>
      <Header activeTab={activeTab} onTabChange={setActiveTab} />
      <div style={contentStyles}>
        {renderContent()}
      </div>
      {selectedPetForChat && (
        <Chat selectedPet={selectedPetForChat} onClose={handleChatClose} userEmail={currentUser.email} />
      )}
    </div>
  );
};

export default PetApp;