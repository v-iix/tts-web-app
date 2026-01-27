import React, { useState } from "react";

function VoiceSettingsSection({ voiceType, speed, pitch, onSettingsChange }) {
  const [selectedCategory, setSelectedCategory] = useState("all");

  const voiceOptions = {
    chinese: [
      {
        id: "zh-CN-XiaochenNeural",
        name: "晓辰女声",
        description: "友好随意乐观-女声",
      },
      {
        id: "zh-CN-XiaohanNeural",
        name: "晓涵女声",
        description: "温柔温暖情感-女声",
      },
      {
        id: "zh-CN-XiaomengNeural",
        name: "晓萌女声",
        description: "温柔乐观友好-女声",
      },
      {
        id: "zh-CN-XiaomoNeural",
        name: "晓茉女声",
        description: "深沉随意平静-女声",
      },
      {
        id: "zh-CN-XiaoqiuNeural",
        name: "晓秋女声",
        description: "平静有吸引力舒缓-女声",
      },
      {
        id: "zh-CN-XiaorouNeural",
        name: "晓柔女声",
        description: "欢快有吸引力愉快-女声",
      },
      {
        id: "zh-CN-XiaoruiNeural",
        name: "晓蕊女声",
        description: "自信情感嘶哑-女声",
      },
      {
        id: "zh-CN-XiaoshuangNeural",
        name: "晓爽女声",
        description: "清新欢快明亮-女声",
      },
      {
        id: "zh-CN-XiaoxiaoNeural",
        name: "晓晓女声",
        description: "温暖全面生动-女声",
      },
      {
        id: "zh-CN-XiaoyanNeural",
        name: "晓燕女声",
        description: "温暖温柔有同理心-女声",
      },
      {
        id: "zh-CN-XiaoyiNeural",
        name: "晓怡女声",
        description: "明亮情感有吸引力-女声",
      },
      {
        id: "zh-CN-XiaoyouNeural",
        name: "晓莜女声",
        description: "清新欢快明亮-女声",
      },
      {
        id: "zh-CN-XiaoyuMultilingualNeural",
        name: "晓雨女声",
        description: "深沉自信随意-女声",
      },
      {
        id: "zh-CN-XiaozhenNeural",
        name: "晓珍女声",
        description: "平静严肃自信-女声",
      },
      {
        id: "zh-CN-YunfengNeural",
        name: "云峰男声",
        description: "自信生动情感-男声",
      },
      {
        id: "zh-CN-YunhaoNeural",
        name: "云浩男声",
        description: "温暖柔软乐观-男声",
      },
      {
        id: "zh-CN-YunjianNeural",
        name: "云间男声",
        description: "深沉随意有吸引力-男声",
      },
      {
        id: "zh-CN-YunjieNeural",
        name: "云杰男声",
        description: "随意自信温暖-男声",
      },
      {
        id: "zh-CN-YunxiaNeural",
        name: "云侠男声",
        description: "欢快友好情感-男声",
      },
      {
        id: "zh-CN-YunxiaoMultilingualNeural",
        name: "云霄男声",
        description: "温柔随意友好-男声",
      },
      {
        id: "zh-CN-YunxiNeural",
        name: "云侠男声",
        description: "明亮生动欢快-男声",
      },
      {
        id: "zh-CN-YunyangNeural",
        name: "云阳男声",
        description: "正式深沉平静-男声",
      },
      {
        id: "zh-CN-YunyeNeural",
        name: "云烨男声",
        description: "随意深沉平静-男声",
      },
      {
        id: "zh-CN-YunyiMultilingualNeural",
        name: "云逸男声",
        description: "温柔随意友好-男声",
      },
      {
        id: "zh-CN-YunzeNeural",
        name: "云泽男声",
        description: "深沉自信正式-男声",
      },
      {
        id: "wuu-CN-XiaotongNeural",
        name: "晓彤(吴语)女声",
        description: "温暖友好舒缓-女声",
      },
      {
        id: "wuu-CN-YunzheNeural",
        name: "云哲(吴语)男声",
        description: "平静深沉温柔-男声",
      },
      {
        id: "yue-CN-XiaoMinNeural",
        name: "晓敏(粤语)女声",
        description: "明亮清新自信-女声",
      },
      {
        id: "yue-CN-YunSongNeural",
        name: "云松(粤语)男声",
        description: "深沉平静正式-男声",
      },
      {
        id: "zh-CN-henan-YundengNeural",
        name: "云登(河南)男声",
        description: "随意友好生动-男声",
      },
      {
        id: "zh-CN-liaoning-XiaobeiNeural",
        name: "晓贝(辽宁)女声",
        description: "友好随意温柔-女声",
      },
      {
        id: "zh-CN-shaanxi-XiaoniNeural",
        name: "晓倪(山西)女声",
        description: "自信有吸引力随意-女声",
      },
      {
        id: "zh-CN-shandong-YunxiangNeural",
        name: "云翔(山东)男声",
        description: "随意生动强烈-男声",
      },
      {
        id: "zh-CN-sichuan-YunxiNeural",
        name: "云溪(四川)男声",
        description: "随意生动温柔-男声",
      },
      {
        id: "zh-HK-HiuGaaiNeural",
        name: "HiuGaai(香港)女声",
        description: "清新明亮清晰-女声",
      },
      {
        id: "zh-HK-HiuMaanNeural",
        name: "HiuMaani(香港)女声",
        description: "明亮乐观-女声",
      },
      {
        id: "zh-HK-WanLungNeural",
        name: "WanLungi(香港)男声",
        description: "平静正式-男声",
      },
      {
        id: "zh-TW-HsiaoChenNeural",
        name: "HsiaoCheni(台湾)女声",
        description: "柔软体贴-女声",
      },
      {
        id: "zh-TW-HsiaoYuNeural",
        name: "HsiaoYu(台湾)女声",
        description: "清新明亮清晰-女声",
      },
      {
        id: "zh-TW-YunJheNeural",
        name: "YunJhe(台湾)男声",
        description: "有吸引力温柔-男声",
      },
    ],
    // english: [
    //   {
    //     id: "english_female1",
    //     name: "Aria 女声",
    //     description: "自然英文女声 - 自动翻译中文",
    //   },
    //   {
    //     id: "english_female2",
    //     name: "Jenny 女声",
    //     description: "清晰英文女声 - 自动翻译中文",
    //   },
    //   {
    //     id: "english_female3",
    //     name: "Ashley 女声",
    //     description: "柔和英文女声 - 自动翻译中文",
    //   },
    //   {
    //     id: "english_male1",
    //     name: "Guy 男声",
    //     description: "深沉英文男声 - 自动翻译中文",
    //   },
    //   {
    //     id: "english_male2",
    //     name: "Davis 男声",
    //     description: "稳重英文男声 - 自动翻译中文",
    //   },
    //   {
    //     id: "english_male3",
    //     name: "Brian 男声",
    //     description: "活力英文男声 - 自动翻译中文",
    //   },
    // ],
    japanese: [
      {
        id: "ja-JP-AoiNeural",
        name: "Aoi(日语)女声",
        description: "好奇欢快-女声",
      },
      {
        id: "ja-JP-KeitaNeural",
        name: "Keita(日语)男声",
        description: "轻松有趣-男声",
      },
      {
        id: "ja-JP-ShioriNeural",
        name: "Shiori(日语)女声",
        description: "日文-女声",
      },
    ],
    korean: [
      {
        id: "ko-KR-GookMinNeural",
        name: "GookMin(韩语)男声",
        description: "韩文-男声",
      },
      {
        id: "ko-KR-JiMinNeural",
        name: "JiMin(韩语)女声",
        description: "韩文-女声",
      },
      {
        id: "ko-KR-SeoHyeonNeural",
        name: "SeoHyeon(韩语)女声",
        description: "好奇欢快-女声",
      },
    ],
  };

  const getFilteredVoices = () => {
    if (selectedCategory === "all") {
      return [
        ...voiceOptions.chinese,
        // ...voiceOptions.english,
        ...voiceOptions.japanese,
        ...voiceOptions.korean,
      ];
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
      // ...voiceOptions.english,
      ...voiceOptions.japanese,
      ...voiceOptions.korean,
    ];
    const currentVoice = allVoices.find((voice) => voice.id === voiceType);
    return currentVoice ? currentVoice.description : "默认值为晓晓女声";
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
            {/* <option value="english">英文语音</option> */}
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
            min="0.5"
            max="2"
            step="0.1"
            value={speed}
            onChange={handleSpeedChange}
          />
          <span className="value-display">{speed.toFixed(1)}</span>
        </div>

        <div className="setting-item">
          <label htmlFor="pitch">音调:</label>
          <input
            type="range"
            id="pitch"
            min="0.5"
            max="2"
            step="0.1"
            value={pitch}
            onChange={handlePitchChange}
          />
          <span className="value-display">{pitch.toFixed(1)}</span>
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
