import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'
import './Lectures.css'

const API_URL = 'http://localhost:8000'

function Lectures() {
  const [lectures, setLectures] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchLectures()
  }, [])

  const fetchLectures = async () => {
    try {
      const response = await axios.get(`${API_URL}/lectures`)
      setLectures(response.data)
      setLoading(false)
    } catch (err) {
      setError('Ошибка загрузки лекций')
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
    <div className="lectures-page">
      <h1 className="page-title">Лекции</h1>
      <div className="lectures-grid">
        {lectures.map((lecture) => (
          <Link 
            key={lecture.id} 
            to={`/lectures/${lecture.id}`}
            className="lecture-card"
          >
            <div className="lecture-number">Лекция {lecture.id}</div>
            <div className="lecture-content">
              <h2>{lecture.title}</h2>
              <p className="lecture-preview">
                {lecture.content.substring(0, 150)}...
              </p>
              {lecture.video_url && (
                <span className="video-badge">🎥 Есть видео</span>
              )}
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

export default Lectures

