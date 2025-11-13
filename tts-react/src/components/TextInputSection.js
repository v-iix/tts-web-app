import React from "react";

function TextInputSection({ text, onTextChange, charCount }) {
  const handleTextChange = (e) => {
    onTextChange(e.target.value);
  };

  return (
    <section className="text-input-section">
      <h2>输入文本</h2>
      <div className="input-container">
        <textarea
          value={text}
          onChange={handleTextChange}
          placeholder="请输入要转换为语音的文本..."
          className="text-input"
          rows={6}
        />
        <div className="input-info">
          <div className="character-count">
            字符数: <span>{charCount}</span>
          </div>
        </div>
      </div>
    </section>
  );
}

export default TextInputSection;
