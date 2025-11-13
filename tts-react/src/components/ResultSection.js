import React from 'react';

function ResultSection({ audioUrl, onReset }) {
  const handleDownload = () => {
    if (audioUrl) {
      const a = document.createElement('a');
      a.href = audioUrl;
      a.download = 'tts_audio.mp3';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }
  };

  if (!audioUrl) {
    return null;
  }

  return (
    <section className="result-section">
      <h2>生成结果</h2>
      
      <div className="audio-player">
        <audio controls src={audioUrl} className="audio-element">
          您的浏览器不支持音频播放
        </audio>
        
        <div className="audio-actions">
          <button className="btn-secondary" onClick={handleDownload}>
            下载音频
          </button>
          <button className="btn-reset" onClick={onReset}>
            重新生成
          </button>
        </div>
      </div>
    </section>
  );
}

export default ResultSection;