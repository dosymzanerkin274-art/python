import { useState } from 'react'
import './VideoPlayer.css'

function VideoPlayer({ url, title }) {
  const [error, setError] = useState(false)

  // Проверяем, является ли URL YouTube
  const isYouTube = url && (
    url.includes('youtube.com') || 
    url.includes('youtu.be') ||
    url.includes('youtube-nocookie.com')
  )

  // Извлекаем ID из YouTube URL
  const getYouTubeId = (url) => {
    if (!url) return null
    
    // Различные форматы YouTube URL
    const patterns = [
      /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)/,
      /youtube\.com\/watch\?.*v=([^&\n?#]+)/
    ]
    
    for (const pattern of patterns) {
      const match = url.match(pattern)
      if (match) return match[1]
    }
    
    return null
  }

  const youtubeId = isYouTube ? getYouTubeId(url) : null
  const embedUrl = youtubeId 
    ? `https://www.youtube.com/embed/${youtubeId}?rel=0&modestbranding=1`
    : null

  // Если это YouTube видео
  if (isYouTube && embedUrl) {
    return (
      <div className="video-player-container">
        <div className="video-wrapper">
          <iframe
            src={embedUrl}
            title={title || 'Видео'}
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
            allowFullScreen
            className="video-iframe"
            onError={() => setError(true)}
          />
        </div>
      </div>
    )
  }

  // Если это обычное видео (mp4, webm и т.д.) - только если это не YouTube
  if (url && !isYouTube && (url.endsWith('.mp4') || url.endsWith('.webm') || url.endsWith('.ogg'))) {
    return (
      <div className="video-player-container">
        <div className="video-wrapper">
          <video
            controls
            className="video-element"
            onError={() => setError(true)}
          >
            <source src={url} type={`video/${url.split('.').pop()}`} />
            Ваш браузер не поддерживает видео.
          </video>
        </div>
      </div>
    )
  }

  // Если URL не распознан или ошибка
  if (error || !url || url.includes('example.com')) {
    return (
      <div className="video-error">
        <div className="error-icon">⚠️</div>
        <p>Видео недоступно</p>
        <p className="error-hint">
          {url && url.includes('example.com') 
            ? 'Это демо-ссылка. Добавьте реальную ссылку на видео в настройках.'
            : 'Проверьте ссылку на видео или попробуйте позже.'}
        </p>
        {url && !url.includes('example.com') && (
          <a 
            href={url} 
            target="_blank" 
            rel="noopener noreferrer"
            className="external-link"
          >
            Открыть в новой вкладке
          </a>
        )}
      </div>
    )
  }

  // Fallback - если URL не распознан, показываем ссылку
  return (
    <div className="video-error">
      <div className="error-icon">📹</div>
      <p>Видео будет открыто в новой вкладке</p>
      <a 
        href={url} 
        target="_blank" 
        rel="noopener noreferrer"
        className="external-link"
      >
        Открыть видео
      </a>
    </div>
  )
}

export default VideoPlayer

