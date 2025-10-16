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
  const priceDisplay = document.getElementById("price");
  const currentCost = document.getElementById("current-cost");
  const generateBtn = document.getElementById("generate-btn");
  const paymentModal = document.getElementById("payment-modal");
  const closeModal = document.querySelector(".close");
  const paymentStatus = document.getElementById("payment-status");
  const audioPlayer = document.getElementById("audio-player");
  const generatedAudio = document.getElementById("generated-audio");
  const downloadBtn = document.getElementById("download-btn");

  // 字符计数和费用计算
  textInput.addEventListener("input", function () {
    const text = textInput.value;
    const charCountValue = text.length;
    charCount.textContent = charCountValue;

    // 计算费用
    const pricePerChar = parseFloat(priceDisplay.textContent);
    let cost = charCountValue * pricePerChar;
    cost = Math.max(cost, 1); // 最低消费1元
    currentCost.textContent = cost.toFixed(2);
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

    // 创建订单
    createOrder(text);
  });

  // 关闭模态框
  closeModal.addEventListener("click", function () {
    paymentModal.style.display = "none";
    if (paymentCheckInterval) {
      clearInterval(paymentCheckInterval);
    }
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

  // 点击模态框外部关闭
  window.addEventListener("click", function (event) {
    if (event.target === paymentModal) {
      paymentModal.style.display = "none";
      if (paymentCheckInterval) {
        clearInterval(paymentCheckInterval);
      }
    }
  });
});

// 创建订单
async function createOrder(text) {
  try {
    const voiceType = document.getElementById("voice-type").value;
    const speed = document.getElementById("speed").value;
    const pitch = document.getElementById("pitch").value;
    const cost = parseFloat(
      document.getElementById("current-cost").textContent
    );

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
        cost: cost,
      }),
    });

    const data = await response.json();

    if (data.success) {
      currentOrderId = data.orderId;
      showPaymentModal(data.qrCodeUrl);
      startPaymentCheck();
    } else {
      alert("创建订单失败: " + data.message);
    }
  } catch (error) {
    console.error("创建订单错误:", error);
    alert("网络错误，请重试");
  }
}

// 显示支付模态框
function showPaymentModal(qrCodeUrl) {
  const qrcodeContainer = document.getElementById("qrcode-container");
  const paymentModal = document.getElementById("payment-modal");
  const paymentStatus = document.getElementById("payment-status");

  // 清空之前的二维码
  qrcodeContainer.innerHTML = "";

  // 创建二维码图片
  const qrCodeImg = document.createElement("img");
  qrCodeImg.src = qrCodeUrl;
  qrCodeImg.alt = "微信支付二维码";
  qrcodeContainer.appendChild(qrCodeImg);

  // 重置状态
  paymentStatus.textContent = "等待支付...";
  paymentStatus.className = "";

  // 显示模态框
  paymentModal.style.display = "block";
}

// 开始支付状态检查
function startPaymentCheck() {
  paymentCheckInterval = setInterval(async () => {
    try {
      const response = await fetch(
        `/api/check-payment?orderId=${currentOrderId}`
      );
      const data = await response.json();

      if (data.paid) {
        // 支付成功
        clearInterval(paymentCheckInterval);
        document.getElementById("payment-status").textContent =
          "支付成功，正在生成语音...";
        document.getElementById("payment-status").className = "success";

        // 获取生成的语音
        getGeneratedAudio();
      } else if (data.expired) {
        // 支付超时
        clearInterval(paymentCheckInterval);
        document.getElementById("payment-status").textContent =
          "支付超时，请重新生成订单";
        document.getElementById("payment-status").className = "error";
      }
    } catch (error) {
      console.error("检查支付状态错误:", error);
    }
  }, 3000); // 每3秒检查一次
}

// 获取生成的语音
async function getGeneratedAudio() {
  try {
    const response = await fetch(`/api/get-audio?orderId=${currentOrderId}`);
    const data = await response.json();

    if (data.success) {
      // 显示音频播放器
      const audioPlayer = document.getElementById("audio-player");
      const generatedAudio = document.getElementById("generated-audio");

      generatedAudio.src = data.audioUrl;
      audioPlayer.classList.remove("hidden");

      // 3秒后自动关闭支付模态框
      setTimeout(() => {
        document.getElementById("payment-modal").style.display = "none";
      }, 3000);
    } else {
      alert("生成语音失败: " + data.message);
    }
  } catch (error) {
    console.error("获取语音错误:", error);
    alert("获取语音失败，请重试");
  }
}
