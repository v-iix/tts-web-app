import React from 'react';

function LoadingSpinner() {
  return (
    <div className="loading-overlay">
      <div className="loading-spinner">
        <div className="spinner"></div>
        <p>处理中，请稍候...</p>
      </div>
    </div>
  );
}

export default LoadingSpinner;