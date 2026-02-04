import React, { useEffect, useState } from "react";
import { getAvailableVoices } from "../services/api";

function VoiceSettingsSection({
  voiceType,
  speed,
  pitch,
  onSettingsChange,
  onError,
  onLoading,
}) {
  const [selectedCategory, setSelectedCategory] = useState("all");
  const [voiceOptions, setVoiceOptions] = useState({
    chinese: [],
    english: [],
    japanese: [],
    korean: [],
  });

  const voiceMapping = {
    "zh-CN-XiaoxiaoNeural": ["晓晓", "温柔（普通话-女音）"],
    "zh-CN-XiaoyiNeural": ["晓伊", "甜美（普通话-女音）"],
    "zh-CN-YunjianNeural": ["云健", "激情（普通话-男音）"],
    "zh-CN-YunxiNeural": ["云希", "生动、阳光（普通话-男音）"],
    "zh-CN-YunxiaNeural": ["云霞", "可爱（普通话-女音）"],
    "zh-CN-YunyangNeural": ["云扬", "专业、可靠（普通话-男音）"],
    "zh-CN-liaoning-XiaobeiNeural": ["小北", "幽默（辽宁-女音）"],
    "zh-CN-shaanxi-XiaoniNeural": ["晓倪", "明亮（陕西-女音）"],
    "zh-HK-HiuGaaiNeural": ["晓佳（香港）", "友好、积极（香港-女音）"],
    "zh-HK-HiuMaanNeural": ["晓敏（香港）", "友好、积极（香港-女音）"],
    "zh-HK-WanLungNeural": ["万龙（香港）", "友好、积极（香港-男音）"],
    "zh-TW-HsiaoChenNeural": ["晓晨（台湾）", "友好、积极（台湾-女音）"],
    "zh-TW-HsiaoYuNeural": ["晓雨（台湾）", "友好、积极（台湾-女音）"],
    "zh-TW-YunJheNeural": ["云哲（台湾）", "友好、积极（台湾-男音）"],
    "ko-KR-InJoonNeural": ["仁俊（韩国）", "友好、积极（韩国-男音）"],
    "ko-KR-SunHiNeural": ["顺熙（韩国）", "友好、积极（韩国-女音）"],
    "ja-JP-KeitaNeural": ["圭太（日本）", "友好、积极（日本-男音）"],
    "ja-JP-NanamiNeural": ["七海（日本）", "友好、积极（日本-女音）"],
  };

  useEffect(() => {
    const fetchVoices = async () => {
      try {
        onLoading(true);
        const response = await getAvailableVoices();
        if (response.success) {
          const chineseVoices = response.voiceTypes.chinese;
          //留下符合voiceMapping的项
          const chineseVoiceOptions = chineseVoices.map((voice) => ({
            id: voice.ShortName,
            name: voiceMapping[voice.ShortName]?.[0] || voice.ShortName,
            description:
              voiceMapping[voice.ShortName]?.[1] ||
              voice.VoiceTag["VoicePersonalities"],
            sort:
              voice.ShortName.slice(0, 5) === "zh-CN"
                ? 0
                : voice.ShortName.slice(0, 5) === "zh-HK"
                  ? 1
                  : 2,
          }));

          chineseVoiceOptions.sort((a, b) => a.sort - b.sort);

          const japaneseVoices = response.voiceTypes.japanese;
          const japaneseVoiceOptions = japaneseVoices.map((voice) => ({
            id: voice.ShortName,
            name: voiceMapping[voice.ShortName]?.[0] || voice.ShortName,
            description:
              voiceMapping[voice.ShortName]?.[1] ||
              voice.VoiceTag["VoicePersonalities"],
          }));

          const koreanVoices = response.voiceTypes.korean;
          const koreanVoiceOptions = koreanVoices.map((voice) => ({
            id: voice.ShortName,
            name: voiceMapping[voice.ShortName]?.[0] || voice.ShortName,
            description:
              voiceMapping[voice.ShortName]?.[1] ||
              voice.VoiceTag["VoicePersonalities"],
          }));

          const formattedVoices = {
            chinese: chineseVoiceOptions,
            japanese: japaneseVoiceOptions,
            korean: koreanVoiceOptions,
          };

          // 过滤 id 不在 voiceMapping 中的项。不同的服务器会返回不同的语音类型，造成合成语音失败，统一使用 voiceMapping 中的项
          Object.keys(formattedVoices).forEach((key) => {
            formattedVoices[key] = formattedVoices[key].filter(
              (voice) => voiceMapping[voice.id],
            );
          });

          setVoiceOptions(formattedVoices);
        } else {
          onError(response.message || "获取语音类型失败！");
        }
      } catch (error) {
        onError("获取语音类型失败！");
      } finally {
        onLoading(false);
      }
    };
    fetchVoices();
  }, []);

  const getFilteredVoices = () => {
    const { chinese = [], japanese = [], korean = [] } = voiceOptions;
    if (selectedCategory === "all") {
      return [...chinese, ...japanese, ...korean];
    }
    return voiceOptions[selectedCategory] || [];
  };

  const handleCategoryChange = (e) => {
    setSelectedCategory(e.target.value);
  };

  const handleVoiceTypeChange = (e) => {
    onSettingsChange({
      voiceType: e.target.value,
      speed,
      pitch,
    });
  };

  const handleSpeedChange = (e) => {
    const newSpeed = parseFloat(e.target.value);
    onSettingsChange({
      voiceType,
      speed: newSpeed,
      pitch,
    });
  };

  const handlePitchChange = (e) => {
    const newPitch = parseFloat(e.target.value);
    onSettingsChange({
      voiceType,
      speed,
      pitch: newPitch,
    });
  };

  const getCurrentVoiceDescription = () => {
    const allVoices = [
      ...voiceOptions.chinese,
      ...voiceOptions.japanese,
      ...voiceOptions.korean,
    ];
    const currentVoice = allVoices.find((voice) => voice.id === voiceType);
    return currentVoice ? currentVoice.description : "默认为晓晓女声";
  };

  return (
    <section className="voice-settings">
      <h2>语音设置</h2>

      <div className="settings-grid">
        <div className="setting-item">
          <label htmlFor="voice-category">语音分类:</label>
          <select
            id="voice-category"
            value={selectedCategory}
            onChange={handleCategoryChange}
          >
            <option value="all">全部语音</option>
            <option value="chinese">中国语音</option>
            <option value="japanese">日语语音</option>
            <option value="korean">韩语语音</option>
          </select>
        </div>

        <div className="setting-item">
          <label htmlFor="voice-type">语音选择:</label>
          <select
            id="voice-type"
            value={voiceType}
            onChange={handleVoiceTypeChange}
          >
            {getFilteredVoices().map((voice) => (
              <option key={voice.id} value={voice.id}>
                {voice.name}
              </option>
            ))}
          </select>
        </div>

        <div className="setting-item">
          <label htmlFor="speed">语速:</label>
          <input
            type="range"
            id="speed"
            min="0.25"
            max="2"
            step="0.25"
            value={speed}
            onChange={handleSpeedChange}
          />
          <span className="value-display">{speed.toFixed(2)}</span>
        </div>

        <div className="setting-item">
          <label htmlFor="pitch">音调:</label>
          <input
            type="range"
            id="pitch"
            min="0.25"
            max="2"
            step="0.25"
            value={pitch}
            onChange={handlePitchChange}
          />
          <span className="value-display">{pitch.toFixed(2)}</span>
        </div>
      </div>

      <div className="voice-description">
        <p>当前选择: {getCurrentVoiceDescription()}</p>
      </div>

      <div className="translation-notice">
        <p>💡 选择英文语音时，中文文本将自动翻译为英文后合成语音（暂未开放）</p>
      </div>
    </section>
  );
}

export default VoiceSettingsSection;
