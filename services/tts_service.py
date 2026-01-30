import os
import logging
from abc import ABC, abstractmethod
import edge_tts
import asyncio


class BaseTTSService(ABC):
    """TTS服务基类"""

    @abstractmethod
    def generate_audio(self, text, output_path, voice_type, speed=1.0, pitch=1.0):
        pass

    @abstractmethod
    async def async_get_available_voices(self):
        pass


class EdgeTTSService(BaseTTSService):
    """Edge TTS 服务实现"""

    def __init__(self):
        self.logger = logging.getLogger(__name__)

        # 语音映射
        self.voice_mapping = None

        # 语速映射 (speed: 0.25 to +2.0 -> Edge TTS rate: -75% to +100%)
        self.speed_mapping = {
            0.25: "-75%",
            0.5: "-50%",
            0.75: "-25%",
            1.0: "+0%",
            1.25: "+25%",
            1.5: "+50%",
            1.75: "+75%",
            2.0: "+100%",
        }

        # 音高映射 (pitch: 0.25 to +2.0 -> Edge TTS pitch: -75Hz to +100Hz)
        self.pitch_mapping = {
            0.25: "-75Hz",
            0.5: "-50Hz",
            0.75: "-25Hz",
            1.0: "+0Hz",
            1.25: "+25Hz",
            1.5: "+50Hz",
            1.75: "+75Hz",
            2.0: "+100Hz",
        }

    def generate_audio(
        self,
        text,
        output_path,
        voice_type="zh-CN-XiaoxiaoNeural",
        speed=1.0,
        pitch=1.0,
    ):

        if self.voice_mapping is None:
            available_voices = asyncio.run(self.async_get_available_voices())
            # 获取shortname，生成新的映射
            self.voice_mapping = {
                v["ShortName"]: v["ShortName"] for v in available_voices["all"]
            }

        # 获取对应的Edge语音
        voice_name = self.voice_mapping.get(voice_type, "zh-CN-XiaoxiaoNeural")

        # 转换语速
        rate = self.speed_mapping.get(round(speed, 2), "+0%")

        # 转换音高
        pitch = self.pitch_mapping.get(round(pitch, 2), "+0Hz")

        async def async_generate_audio():
            try:

                # 确保输出目录存在
                os.makedirs(os.path.dirname(output_path), exist_ok=True)

                communicate = edge_tts.Communicate(
                    text=text, voice=voice_name, rate=rate, pitch=pitch
                )

                await communicate.save(output_path)

                # 验证文件
                if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                    self.logger.info(f"Edge TTS 生成成功: {output_path}")
                    return True
                else:
                    self.logger.error(f"Edge TTS 生成失败: {output_path}")
                    return False

            except Exception as e:
                self.logger.error(f"Edge TTS 错误: {e}")
                return False

        return asyncio.run(async_generate_audio())

    async def async_get_available_voices(self):
        """返回可用语音列表"""
        try:
            voices = await edge_tts.list_voices()
            # 筛选出需要的字段
            selected_keys = ["ShortName", "Locale", "Gender", "VoiceTag"]
            chinese_voices = [
                {k: v[k] for k in selected_keys}
                for v in voices
                if "zh-" in v["Locale"].lower()
            ]
            korean_voices = [
                {k: v[k] for k in selected_keys}
                for v in voices
                if "ko-" in v["Locale"].lower()
                and "HyunsuMultilingual" not in v["ShortName"]
            ]
            japanese_voices = [
                {k: v[k] for k in selected_keys}
                for v in voices
                if "ja-" in v["Locale"].lower()
            ]
            all_voices = chinese_voices + korean_voices + japanese_voices
            available_voices = {
                "all": all_voices,
                "chinese": chinese_voices,
                "korean": korean_voices,
                "japanese": japanese_voices,
            }

        except Exception as e:
            self.logger.error(f"获取语音列表失败: {e}")
            available_voices = {
                "chinese": [],
                "korean": [],
                "japanese": [],
            }

        return available_voices
