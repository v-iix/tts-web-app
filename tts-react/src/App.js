import React, { useState } from "react";
import HeaderSection from "./components/HeaderSection";
import TextInputSection from "./components/TextInputSection";
import VoiceSettingsSection from "./components/VoiceSettingsSection";
import GenerateSection from "./components/GenerateSection";
import ResultSection from "./components/ResultSection";
import LoadingSpinner from "./components/LoadingSpinner";
import { createOrder, getAudio, generateAudio } from "./services/api";
import { CONFIG } from "./config";
import "./styles/App.css";

function App() {
  const [text, setText] = useState("");
  const [voiceType, setVoiceType] = useState("zh-CN-XiaoxiaoNeural");
  const [speed, setSpeed] = useState(1.0);
  const [pitch, setPitch] = useState(1.0);
  const [audioUrl, setAudioUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSetError = (message) => {
    setError(message);
  };

  const handleSetLoading = (isLoading) => {
    setLoading(isLoading);
  };

  // 处理文本输入变化
  const handleTextChange = (newText) => {
    setText(newText);
    handleSetError("");
  };

  // 处理语音设置变化
  const handleVoiceSettingsChange = (settings) => {
    setVoiceType(settings.voiceType);
    setSpeed(settings.speed);
    setPitch(settings.pitch);
  };

  // 生成语音
  const handleCreateOrder = async () => {
    if (!text.trim()) {
      handleSetError("请输入要转换的文本！");
      return;
    }

    handleSetLoading(true);
    handleSetError("");

    try {
      const orderData = {
        text: text.trim(),
        voiceType,
        speed,
        pitch,
        client_ip: window.location.hostname,
      };

      const response = await createOrder(orderData);

      if (response.success) {
        const generateResponse = await generateAudio(response.orderId);
        if (generateResponse.success) {
          fetchGeneratedAudio(response.orderId);
        } else {
          handleSetError(generateResponse.message || "生成音频失败");
        }
      } else {
        handleSetError(response.message || "创建请求失败！");
      }
    } catch (err) {
      handleSetError("网络错误，请重试！");
      console.error("生成语音失败:", err);
    } finally {
      handleSetLoading(false);
    }
  };

  // 获取生成的音频
  const fetchGeneratedAudio = async (orderId) => {
    try {
      const response = await getAudio(orderId);

      if (response.success) {
        let audioUrl = response.audioUrl;
        if (audioUrl.startsWith("/")) {
          audioUrl = `${CONFIG.API_BASE_URL}${audioUrl}`;
        }
        setAudioUrl(audioUrl);
      } else {
        handleSetError(response.message || "获取音频失败！");
      }
    } catch (err) {
      handleSetError("获取音频失败！");
      console.error("获取音频失败:", err);
    }
  };

  // 重置状态
  const handleReset = () => {
    setText("");
    setVoiceType("zh-CN-XiaoxiaoNeural");
    setSpeed(1.0);
    setPitch(1.0);
    setAudioUrl("");
    handleSetLoading(false);
    handleSetError("");
  };

  return (
    <div className="app">
      <div className="container">
        <HeaderSection />
        <main>
          <TextInputSection
            text={text}
            onTextChange={handleTextChange}
            charCount={text.length}
          />

          <VoiceSettingsSection
            voiceType={voiceType}
            speed={speed}
            pitch={pitch}
            onSettingsChange={handleVoiceSettingsChange}
            onError={handleSetError}
            onLoading={handleSetLoading}
          />

          <GenerateSection
            onCreateOrder={handleCreateOrder}
            loading={loading}
          />

          <ResultSection audioUrl={audioUrl} onReset={handleReset} />
        </main>
        {error && <div className="error-message">{error}</div>}
        {loading && <LoadingSpinner />}
        <footer>
          <p> {new Date().getFullYear()} 区一中·安</p>
        </footer>
      </div>
    </div>
  );
}

export default App;
