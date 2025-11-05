// 全局变量
let currentOrderId = null;
let paymentCheckInterval = null;

// DOM加载完成后初始化
document.addEventListener("DOMContentLoaded", function () {
  // 获取DOM元素
  const textInput = document.getElementById("text-input");
  const charCount = document.getElementById("char-count");
  const speedSlider = document.getElementById("speed");
  const speedValue = document.getElementById("speed-value");
  const pitchSlider = document.getElementById("pitch");
  const pitchValue = document.getElementById("pitch-value");
  const generateBtn = document.getElementById("generate-btn");
  const generatedAudio = document.getElementById("generated-audio");
  const downloadBtn = document.getElementById("download-btn");

  // 字符计数
  textInput.addEventListener("input", function () {
    const text = textInput.value;
    const charCountValue = text.length;
    charCount.textContent = charCountValue;
  });

  // 语速滑块
  speedSlider.addEventListener("input", function () {
    speedValue.textContent = speedSlider.value;
  });

  // 音调滑块
  pitchSlider.addEventListener("input", function () {
    pitchValue.textContent = pitchSlider.value;
  });

  // 生成语音按钮点击事件
  generateBtn.addEventListener("click", function () {
    const text = textInput.value.trim();
    if (!text) {
      alert("请输入要转换的文本");
      return;
    }

    // 创建请求
    createOrder(text);
  });

  // 下载按钮点击事件
  downloadBtn.addEventListener("click", function () {
    const audioSrc = generatedAudio.src;
    if (audioSrc) {
      const a = document.createElement("a");
      a.href = audioSrc;
      a.download = "tts_audio.mp3";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }
  });
});

// 创建请求
async function createOrder(text) {
  try {
    const voiceType = document.getElementById("voice-type").value;
    const speed = document.getElementById("speed").value;
    const pitch = document.getElementById("pitch").value;

    const response = await fetch("/api/create-order", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text: text,
        voiceType: voiceType,
        speed: parseFloat(speed),
        pitch: parseFloat(pitch),
      }),
    });

    const data = await response.json();

    if (data.success) {
      currentOrderId = data.orderId;
      document.getElementById("generate-status").textContent =
        "正在生成语音...";
      await generateAudio(currentOrderId);
    } else {
      alert("创建请求失败: " + data.message);
    }
  } catch (error) {
    alert("网络错误，请重试");
  }
}

// 生成语音
async function generateAudio(orderId) {
  try {
    const response = await fetch(`/api/generate-audio?orderId=${orderId}`);
    const data = await response.json();

    if (data.success) {
      document.getElementById("generate-status").textContent =
        data.message +
        "（此语音完全免费，可以商用。使用时请遵守相关法律法规，一切后果自负）";
      await getGeneratedAudio(orderId);
    } else {
      document.getElementById("generate-status").textContent = data.message;
    }
  } catch (error) {
    alert("网络错误，请重试");
  }
}

// 获取生成的语音
async function getGeneratedAudio(orderId) {
  try {
    const response = await fetch(`/api/get-audio?orderId=${orderId}`);
    const data = await response.json();

    if (data.success) {
      // 显示音频播放器
      const audioPlayer = document.getElementById("audio-player");
      const generatedAudio = document.getElementById("generated-audio");

      generatedAudio.src = data.audioUrl;
      audioPlayer.classList.remove("hidden");
    } else {
      alert("生成语音失败: " + data.message);
    }
  } catch (error) {
    alert("获取语音失败，请重试");
  }
}
