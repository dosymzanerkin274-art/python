import { useState, useEffect } from 'react'
import axios from 'axios'
import VideoPlayer from '../components/VideoPlayer'
import './Videos.css'

const API_URL = 'http://localhost:8000'

function Videos() {
  const [videos, setVideos] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchVideos()
  }, [])

  const fetchVideos = async () => {
    try {
      const response = await axios.get(`${API_URL}/videos`)
      setVideos(response.data)
      setLoading(false)
    } catch (err) {
      setError('Ошибка загрузки видео')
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
    <div className="videos-page">
      <h1 className="page-title">Видеолекции</h1>
      <p className="page-description">
        Смотрите видеолекции для лучшего понимания материала курса
      </p>
      <div className="videos-list">
        {videos.map((video) => (
          <div key={video.id} className="video-item">
            <div className="video-header">
              <h2>{video.title}</h2>
              {video.lecture_id && (
                <span className="lecture-badge">К лекции {video.lecture_id}</span>
              )}
            </div>
            {video.description && (
              <p className="video-description">{video.description}</p>
            )}
            <div className="video-player-wrapper">
              <VideoPlayer url={video.url} title={video.title} />
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default Videos

