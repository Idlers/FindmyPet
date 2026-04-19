import React from 'react';
import type { Pet } from './types';

interface ViewerProps {
  pet: Pet;
  onNext: () => void;
  onLike: (pet: Pet) => Promise<void>;
}

const viewerStyles: React.CSSProperties = {
  padding: '20px'
};

const cardStyles: React.CSSProperties = {
  background: 'white',
  borderRadius: '16px',
  overflow: 'hidden',
  boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
  marginBottom: '20px'
};

const imageContainerStyles: React.CSSProperties = {
  position: 'relative'
};

const imgStyles: React.CSSProperties = {
  width: '100%',
  height: '400px',
  objectFit: 'cover'
};

const petNameStyles: React.CSSProperties = {
  position: 'absolute',
  bottom: '20px',
  left: '20px',
  color: 'white',
  fontSize: '28px',
  fontWeight: 'bold',
  textShadow: '2px 2px 4px rgba(0,0,0,0.5)'
};

const descriptionStyles: React.CSSProperties = {
  padding: '20px',
  fontSize: '16px',
  lineHeight: '1.5',
  color: 'black'
};

const buttonsStyles: React.CSSProperties = {
  display: 'flex',
  justifyContent: 'center',
  gap: '40px'
};

const dislikeBtnStyles: React.CSSProperties = {
  width: '64px',
  height: '64px',
  borderRadius: '50%',
  border: 'none',
  fontSize: '32px',
  cursor: 'pointer',
  background: '#ff4444',
  color: 'white',
  transition: 'transform 0.2s'
};

const likeBtnStyles: React.CSSProperties = {
  width: '64px',
  height: '64px',
  borderRadius: '50%',
  border: 'none',
  fontSize: '32px',
  cursor: 'pointer',
  background: '#4caf50',
  color: 'white',
  transition: 'transform 0.2s'
};

const Viewer: React.FC<ViewerProps> = ({ pet, onNext, onLike }) => {
  const handleLike = async () => {
    console.log('ЛАЙКНУТА АНКЕТА:', pet.pet_name);
    await onLike(pet);
    onNext();
  };

  const handleDislike = () => {
    console.log('Дизлайк:', pet.pet_name);
    onNext();
  };

  return (
    <div style={viewerStyles}>
      <div style={cardStyles}>
        <div style={imageContainerStyles}>
          <img src={pet.image} alt={pet.pet_name} style={imgStyles} />
          <div style={petNameStyles}>{pet.pet_name}</div>
        </div>
        <div style={descriptionStyles}>
          <p><strong>{pet.animal}</strong>, {pet.gender}, {pet.age}</p>
          <p>{pet.description}</p>
        </div>
      </div>
      
      <div style={buttonsStyles}>
        <button 
          style={dislikeBtnStyles}
          onClick={handleDislike}
          onMouseEnter={(e) => e.currentTarget.style.transform = 'scale(1.1)'}
          onMouseLeave={(e) => e.currentTarget.style.transform = 'scale(1)'}
        >
          ✖
        </button>
        <button 
          style={likeBtnStyles}
          onClick={handleLike}
          onMouseEnter={(e) => e.currentTarget.style.transform = 'scale(1.1)'}
          onMouseLeave={(e) => e.currentTarget.style.transform = 'scale(1)'}
        >
          ❤️
        </button>
      </div>
    </div>
  );
};

export default Viewer;