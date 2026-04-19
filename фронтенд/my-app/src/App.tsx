import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, useNavigate } from 'react-router-dom';
import PetApp from './PetApp';
import './App.css';

// Компонент главной страницы с формой входа
const MainApp: React.FC = () => {
  const navigate = useNavigate();
  const [isLoginMode, setIsLoginMode] = useState(true);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  useEffect(() => {
    const currentSession = localStorage.getItem('currentSession');
    if (currentSession) {
      const session = JSON.parse(currentSession);
      const now = Date.now();
      if (now - session.timestamp < 3600000) { // Сессия живет 1 час
        navigate('/petapp');
      } else {
        localStorage.removeItem('currentSession');
      }
    }
  }, [navigate]);

  const handleLogin = () => {
    if (!email || !password) {
      setError('Пожалуйста, заполните все поля');
      setSuccess('');
      return;
    }


    const users = localStorage.getItem('users');
    const allUsers = users ? JSON.parse(users) : {};
    
    if (allUsers[email] && allUsers[email].password === password) {
      
      const session = {
        email: email,
        name: allUsers[email].name,
        timestamp: Date.now()
      };
      localStorage.setItem('currentSession', JSON.stringify(session));
      
      setError('');
      setSuccess('Вход выполнен успешно!');
      
      setTimeout(() => {
        navigate('/petapp');
      }, 500);
    } else {
      setError('Неверный email или пароль');
      setSuccess('');
    }
  };

  const handleRegister = () => {
    if (!name || !email || !password) {
      setError('Пожалуйста, заполните все поля');
      setSuccess('');
      return;
    }
    
    if (password.length < 4) {
      setError('Пароль должен содержать минимум 4 символа');
      setSuccess('');
      return;
    }


    const users = localStorage.getItem('users');
    const allUsers = users ? JSON.parse(users) : {};
    
    if (allUsers[email]) {
      setError('Пользователь с таким email уже существует');
      setSuccess('');
      return;
    }

   
    const newUser = {
      name,
      email,
      password,
      registeredAt: new Date().toISOString(),
      likedPets: {}, 
      chats: {} 
    };
    
    allUsers[email] = newUser;
    localStorage.setItem('users', JSON.stringify(allUsers));
    
    const session = {
      email: email,
      name: name,
      timestamp: Date.now()
    };
    localStorage.setItem('currentSession', JSON.stringify(session));
    
    setError('');
    setSuccess('Регистрация прошла успешно!');
    
    setTimeout(() => {
      navigate('/petapp');
    }, 500);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (isLoginMode) {
      handleLogin();
    } else {
      handleRegister();
    }
  };

  return (
    <div className="home-container">
      <div className="auth-panel">
        <div className="auth-buttons-wrapper">
          <h2>{isLoginMode ? 'Добро пожаловать!' : 'Создать аккаунт'}</h2>
          <p>{isLoginMode ? 'Войдите, чтобы продолжить' : 'Зарегистрируйтесь, чтобы начать'}</p>
          
          <form onSubmit={handleSubmit} className="auth-form">
            {!isLoginMode && (
              <input
                type="text"
                placeholder="Ваше имя"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="auth-input"
                required
              />
            )}
            
            <input
              type="email"
              placeholder="Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="auth-input"
              required
            />
            
            <input
              type="password"
              placeholder="Пароль"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="auth-input"
              required
            />
            
            {error && <div className="error-message">{error}</div>}
            {success && <div className="success-message">{success}</div>}
            
            <button type="submit" className="auth-btn login-btn">
              {isLoginMode ? 'Войти' : 'Зарегистрироваться'}
            </button>
            
            <button 
              type="button"
              className="switch-mode-btn"
              onClick={() => {
                setIsLoginMode(!isLoginMode);
                setError('');
                setSuccess('');
                setEmail('');
                setPassword('');
                setName('');
              }}
            >
              {isLoginMode ? 'Нет аккаунта? Зарегистрироваться' : 'Уже есть аккаунт? Войти'}
            </button>
          </form>
        </div>
      </div>
      <div className="overlay"></div>
    </div>
  );
};

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<MainApp />} />
          <Route path="/petapp" element={<PetApp />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;