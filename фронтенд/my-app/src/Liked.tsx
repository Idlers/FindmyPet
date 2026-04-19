import React, { useState, useEffect } from 'react';
import type { LikedPet } from './types';

interface LikedProps {
  onChatOpen: (pet: LikedPet) => void;
  refreshTrigger: number;
  userEmail?: string;
}

const likedStyles: React.CSSProperties = {
  padding: '20px'
};

const cardStyles: React.CSSProperties = {
  background: 'white',
  borderRadius: '16px',
  overflow: 'hidden',
  boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
  marginBottom: '16px',
  display: 'flex',
  alignItems: 'center',
  padding: '12px',
  gap: '16px'
};

const imgStyles: React.CSSProperties = {
  width: '70px',
  height: '70px',
  borderRadius: '12px',
  objectFit: 'cover'
};

const infoStyles: React.CSSProperties = {
  flex: 1
};

const nameStyles: React.CSSProperties = {
  fontSize: '18px',
  fontWeight: 'bold',
  marginBottom: '4px'
};

const detailsStyles: React.CSSProperties = {
  fontSize: '14px',
  color: '#666'
};

const chatBtnStyles: React.CSSProperties = {
  background: '#4caf50',
  border: 'none',
  padding: '8px 16px',
  borderRadius: '20px',
  color: 'white',
  cursor: 'pointer',
  fontSize: '14px'
};

const emptyStyles: React.CSSProperties = {
  textAlign: 'center',
  padding: '40px',
  color: '#666'
};

const Liked: React.FC<LikedProps> = ({ onChatOpen, refreshTrigger, userEmail }) => {
  const [likedPets, setLikedPets] = useState<LikedPet[]>([]);

  useEffect(() => {
    if (userEmail) {
      loadLikedPets();
    }
  }, [refreshTrigger, userEmail]);

  const loadLikedPets = () => {
    const users = localStorage.getItem('users');
    if (users && userEmail) {
      const allUsers = JSON.parse(users);
      const user = allUsers[userEmail];
      if (user && user.likedPets) {
        const pets = Object.values(user.likedPets) as LikedPet[];
        setLikedPets(pets.sort((a, b) => 
          new Date(b.liked_at).getTime() - new Date(a.liked_at).getTime()
        ));
      } else {
        setLikedPets([]);
      }
    }
  };

  if (likedPets.length === 0) {
    return (
      <div style={emptyStyles}>
        <div style={{ fontSize: '48px', marginBottom: '16px' }}>❤️</div>
        <p>У вас пока нет лайкнутых питомцев</p>
        <p style={{ fontSize: '14px' }}>Лайкните питомца, чтобы начать с ним чат!</p>
      </div>
    );
  }

  return (
    <div style={likedStyles}>
      {likedPets.map((pet) => (
        <div key={pet.id} style={cardStyles}>
          <img src={pet.image} alt={pet.pet_name} style={imgStyles} />
          <div style={infoStyles}>
            <div style={nameStyles}>{pet.pet_name}</div>
            <div style={detailsStyles}>
              {pet.animal}, {pet.gender}, {pet.age}
            </div>
            <div style={{ fontSize: '12px', color: '#999', marginTop: '4px' }}>
              Лайкнут: {new Date(pet.liked_at).toLocaleDateString()}
            </div>
          </div>
          <button 
            style={chatBtnStyles}
            onClick={() => onChatOpen(pet)}
          >
            💬 Чат
          </button>
        </div>
      ))}
    </div>
  );
};

export default Liked;