import { useState, useEffect } from 'react'
import { useParams, Link, useNavigate } from 'react-router-dom'
import axios from 'axios'
import './TestDetail.css'

const API_URL = 'http://localhost:8000'

function TestDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [test, setTest] = useState(null)
  const [answers, setAnswers] = useState({})
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchTest()
  }, [id])

  const fetchTest = async () => {
    try {
      const response = await axios.get(`${API_URL}/tests/${id}`)
      setTest(response.data)
      setLoading(false)
    } catch (err) {
      setError('Тест не найден')
      setLoading(false)
    }
  }

  const handleAnswerChange = (questionId, answer) => {
    setAnswers(prev => ({
      ...prev,
      [questionId]: answer
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      const response = await axios.post(`${API_URL}/tests/result`, {
        test_id: parseInt(id),
        answers: answers
      })
      setResult(response.data)
    } catch (err) {
      setError('Ошибка отправки результатов')
      setSubmitting(false)
    }
  }

  if (loading) {
    return <div className="loading">Загрузка...</div>
  }

  if (error || !test) {
    return (
      <div className="error-container">
        <div className="error">{error || 'Тест не найден'}</div>
        <Link to="/tests" className="back-link">← Вернуться к тестам</Link>
      </div>
    )
  }

  if (result) {
    const percentage = Math.round((result.correct / result.total) * 100)
    return (
      <div className="test-result">
        <div className="result-card">
          <h1>Результаты теста</h1>
          <div className="result-stats">
            <div className="stat">
              <div className="stat-value">{result.correct}/{result.total}</div>
              <div className="stat-label">Правильных ответов</div>
            </div>
            <div className="stat">
              <div className="stat-value">{percentage}%</div>
              <div className="stat-label">Процент</div>
            </div>
          </div>
          <div className="result-message">
            {percentage >= 80 ? '🎉 Отлично!' : percentage >= 60 ? '👍 Хорошо!' : '📚 Продолжайте учиться!'}
          </div>
          <div className="result-actions">
            <button onClick={() => navigate('/tests')} className="btn-primary">
              Вернуться к тестам
            </button>
            <button onClick={() => { setResult(null); setAnswers({}) }} className="btn-secondary">
              Пройти снова
            </button>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="test-detail">
      <Link to="/tests" className="back-link">← Вернуться к тестам</Link>
      
      <div className="test-container">
        <h1>{test.title}</h1>
        <form onSubmit={handleSubmit}>
          {test.questions?.map((question, index) => (
            <div key={question.id} className="question-card">
              <h3>
                Вопрос {index + 1}: {question.text}
              </h3>
              
              {question.type === 'single' && (
                <div className="options">
                  {question.options.map((option, optIndex) => (
                    <label key={optIndex} className="option-label">
                      <input
                        type="radio"
                        name={`question-${question.id}`}
                        value={optIndex}
                        checked={answers[question.id] === optIndex}
                        onChange={() => handleAnswerChange(question.id, optIndex)}
                      />
                      <span>{option}</span>
                    </label>
                  ))}
                </div>
              )}

              {question.type === 'multiple' && (
                <div className="options">
                  {question.options.map((option, optIndex) => (
                    <label key={optIndex} className="option-label">
                      <input
                        type="checkbox"
                        checked={(answers[question.id] || []).includes(optIndex)}
                        onChange={(e) => {
                          const current = answers[question.id] || []
                          if (e.target.checked) {
                            handleAnswerChange(question.id, [...current, optIndex])
                          } else {
                            handleAnswerChange(question.id, current.filter(i => i !== optIndex))
                          }
                        }}
                      />
                      <span>{option}</span>
                    </label>
                  ))}
                </div>
              )}

              {question.type === 'true_false' && (
                <div className="options">
                  {question.options.map((option, optIndex) => (
                    <label key={optIndex} className="option-label">
                      <input
                        type="radio"
                        name={`question-${question.id}`}
                        value={optIndex === 0}
                        checked={answers[question.id] === (optIndex === 0)}
                        onChange={() => handleAnswerChange(question.id, optIndex === 0)}
                      />
                      <span>{option}</span>
                    </label>
                  ))}
                </div>
              )}
            </div>
          ))}

          <button 
            type="submit" 
            className="submit-btn"
            disabled={submitting || Object.keys(answers).length < test.questions.length}
          >
            {submitting ? 'Отправка...' : 'Отправить ответы'}
          </button>
        </form>
      </div>
    </div>
  )
}

export default TestDetail

