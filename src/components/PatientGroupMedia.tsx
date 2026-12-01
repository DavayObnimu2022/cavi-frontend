import { useState } from 'react'

import defaultImage from '../assets/default-image.svg'
import defaultVideo from '../assets/default-video.mp4'
import { resolveMediaUrl } from '../utils/media'

interface PatientGroupMediaProps {
  imageUrl?: string | null
  videoUrl?: string | null
  title: string
  variant: 'feed' | 'grid'
}

export default function PatientGroupMedia({
  imageUrl,
  videoUrl,
  title,
  variant,
}: PatientGroupMediaProps) {
  const [imageSrc, setImageSrc] = useState(
    resolveMediaUrl(imageUrl) || defaultImage,
  )
  const [videoSrc, setVideoSrc] = useState(
    resolveMediaUrl(videoUrl) || defaultVideo,
  )

  if (variant === 'grid') {
    return (
      <img
        className="service-media-image"
        src={imageSrc}
        alt={title}
        onError={() => setImageSrc(defaultImage)}
      />
    )
  }

  return (
    <video
      className="service-media-video"
      src={videoSrc}
      poster={imageSrc}
      autoPlay
      muted
      loop
      playsInline
      onError={() => setVideoSrc(defaultVideo)}
    />
  )
}
