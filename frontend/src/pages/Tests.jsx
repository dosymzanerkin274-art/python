import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'
import './Tests.css'

const API_URL = 'http://localhost:8000'

function Tests() {
  const [tests, setTests] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchTests()
  }, [])

  const fetchTests = async () => {
    try {
      const response = await axios.get(`${API_URL}/tests`)
      setTests(response.data)
      setLoading(false)
    } catch (err) {
      setError('Ошибка загрузки тестов')
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="loading">Загрузка...</div>
  }

  if (error) {
    return <div className="error">{error}</div>
  }

  return (
    <div className="tests-page">
      <h1 className="page-title">Тесты</h1>
      <p className="page-description">
        Проверьте свои знания с помощью интерактивных тестов. 
        Каждый тест содержит вопросы по соответствующей лекции.
      </p>
      <div className="tests-grid">
        {tests.map((test) => (
          <Link 
            key={test.id} 
            to={`/tests/${test.id}`}
            className="test-card"
          >
            <div className="test-number">Тест {test.id}</div>
            <div className="test-content">
              <h2>{test.title}</h2>
              <p className="test-info">
                Вопросов: {test.questions?.length || 0}
              </p>
              {test.lecture_id && (
                <span className="lecture-badge">К лекции {test.lecture_id}</span>
              )}
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

export default Tests

