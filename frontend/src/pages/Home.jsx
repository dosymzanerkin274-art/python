import { Link } from 'react-router-dom'
import './Home.css'

function Home() {
  return (
    <div className="home">
      <div className="hero">
        <h1 className="hero-title">Добро пожаловать в <span className="brand-name">Course<span className="logo-dot">.</span><span className="logo-ext">py</span></span></h1>
        <p className="hero-subtitle">
          Изучайте программирование на Python с помощью интерактивных лекций, 
          тестов и практических заданий
        </p>
      </div>

      <div className="features">
        <Link to="/lectures" className="feature-card">
          <div className="feature-icon">📚</div>
          <h2>Лекции</h2>
          <p>10 подробных лекций по основам Python</p>
        </Link>

        <Link to="/tests" className="feature-card">
          <div className="feature-icon">✅</div>
          <h2>Тесты</h2>
          <p>Проверьте свои знания с помощью интерактивных тестов</p>
        </Link>

        <Link to="/videos" className="feature-card">
          <div className="feature-icon">🎥</div>
          <h2>Видео</h2>
          <p>Видеолекции для лучшего понимания материала</p>
        </Link>

        <Link to="/compiler" className="feature-card">
          <div className="feature-icon">💻</div>
          <h2>Компилятор</h2>
          <p>Практикуйтесь прямо в браузере с онлайн-компилятором</p>
        </Link>
      </div>

      <div className="info-section">
        <h2>О курсе</h2>
        <p>
          Этот курс предназначен для начинающих программистов, которые хотят 
          изучить Python с нуля. Вы узнаете основы языка, работу с данными, 
          функции, классы и многое другое. Каждая лекция содержит примеры кода, 
          которые вы можете запустить в нашем онлайн-компиляторе.
        </p>
      </div>
    </div>
  )
}

export default Home

