import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import axios from 'axios'
import VideoPlayer from '../components/VideoPlayer'
import './LectureDetail.css'

const API_URL = 'http://localhost:8000'

function LectureDetail() {
  const { id } = useParams()
  const [lecture, setLecture] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchLecture()
  }, [id])

  const fetchLecture = async () => {
    try {
      const response = await axios.get(`${API_URL}/lectures/${id}`)
      setLecture(response.data)
      setLoading(false)
    } catch (err) {
      setError('Лекция не найдена')
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="loading">Загрузка...</div>
  }

  if (error || !lecture) {
    return (
      <div className="error-container">
        <div className="error">{error || 'Лекция не найдена'}</div>
        <Link to="/lectures" className="back-link">← Вернуться к лекциям</Link>
      </div>
    )
  }

  // Парсим markdown-подобный контент
  const formatContent = (content) => {
    const lines = content.split('\n')
    return lines.map((line, index) => {
      if (line.startsWith('# ')) {
        return <h1 key={index}>{line.substring(2)}</h1>
      } else if (line.startsWith('## ')) {
        return <h2 key={index}>{line.substring(3)}</h2>
      } else if (line.startsWith('```python')) {
        const codeStart = content.indexOf('```python', content.indexOf(line))
        const codeEnd = content.indexOf('```', codeStart + 9)
        const code = content.substring(codeStart + 9, codeEnd).trim()
        return (
          <pre key={index} className="code-block">
            <code>{code}</code>
          </pre>
        )
      } else if (line.trim() && !line.startsWith('```')) {
        return <p key={index}>{line}</p>
      }
      return <br key={index} />
    })
  }

  return (
    <div className="lecture-detail">
      <Link to="/lectures" className="back-link">← Вернуться к лекциям</Link>
      
      <article className="lecture-content">
        <h1>{lecture.title}</h1>
        <div className="lecture-meta">
          <span>Лекция {lecture.id}</span>
          {lecture.video_url && (
            <span className="video-badge">🎥 Есть видео</span>
          )}
        </div>
        
        <div className="content-body">
          {formatContent(lecture.content)}
        </div>

        {lecture.video_url && (
          <div className="video-section">
            <h2>Видеолекция</h2>
            <VideoPlayer url={lecture.video_url} title={lecture.title} />
          </div>
        )}
      </article>
    </div>
  )
}

export default LectureDetail

