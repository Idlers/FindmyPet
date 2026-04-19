import React from 'react';

interface HeaderProps {
  activeTab: 'viewer' | 'profile' | 'chat' | 'liked';
  onTabChange: (tab: 'viewer' | 'profile' | 'chat' | 'liked') => void;
}

const headerStyles: React.CSSProperties = {
  display: 'flex',
  justifyContent: 'space-around',
  padding: '16px',
  background: 'white',
  borderBottom: '1px solid #ddd',
  position: 'sticky',
  top: 0,
  zIndex: 100
};

const btnStyles: React.CSSProperties = {
  background: 'none',
  border: 'none',
  fontSize: '16px',
  padding: '8px 16px',
  cursor: 'pointer',
  borderRadius: '8px',
  transition: 'all 0.2s'
};

const activeBtnStyles: React.CSSProperties = {
  ...btnStyles,
  background: '#e3f2fd',
  color: '#1976d2'
};

const Header: React.FC<HeaderProps> = ({ activeTab, onTabChange }) => {
  const getStyle = (tab: string) => activeTab === tab ? activeBtnStyles : btnStyles;

  return (
    <header style={headerStyles}>
      <button 
        style={getStyle('viewer')} 
        onClick={() => onTabChange('viewer')}
      >
        🏠 Главная
      </button>
      <button 
        style={getStyle('profile')} 
        onClick={() => onTabChange('profile')}
      >
        👤 Профиль
      </button>
      <button 
        style={getStyle('chat')} 
        onClick={() => onTabChange('chat')}
      >
        💬 Чат
      </button>
      <button 
        style={getStyle('liked')} 
        onClick={() => onTabChange('liked')}
      >
        ❤️ Лайкнутые
      </button>
    </header>
  );
};

export default Header;