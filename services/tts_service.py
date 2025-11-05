import os
import logging
from abc import ABC, abstractmethod


class BaseTTSService(ABC):
    """TTS服务基类"""

    @abstractmethod
    def generate_speech(self, text, output_path, voice_type, speed=1.0, pitch=1.0):
        pass

    @abstractmethod
    def get_available_voices(self):
        pass


class EdgeTTSService(BaseTTSService):
    """Edge TTS 服务实现"""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.voice_mapping = {
            "it-IT-AlessioMultilingualNeural": "it-IT-AlessioMultilingualNeural",
            "ja-JP-AoiNeural": "ja-JP-AoiNeural",
            "ja-JP-KeitaNeural": "ja-JP-KeitaNeural",
            "ja-JP-ShioriNeural": "ja-JP-ShioriNeural",
            "ko-KR-GookMinNeural": "ko-KR-GookMinNeural",
            "ko-KR-JiMinNeural": "ko-KR-JiMinNeural",
            "ko-KR-SeoHyeonNeural": "ko-KR-SeoHyeonNeural",
            "wuu-CN-XiaotongNeural": "wuu-CN-XiaotongNeural",
            "wuu-CN-YunzheNeural": "wuu-CN-YunzheNeural",
            "yue-CN-XiaoMinNeural": "yue-CN-XiaoMinNeural",
            "yue-CN-YunSongNeural": "yue-CN-YunSongNeural",
            "zh-CN-henan-YundengNeural": "zh-CN-henan-YundengNeural",
            "zh-CN-liaoning-XiaobeiNeural": "zh-CN-liaoning-XiaobeiNeural",
            "zh-CN-shaanxi-XiaoniNeural": "zh-CN-shaanxi-XiaoniNeural",
            "zh-CN-shandong-YunxiangNeural": "zh-CN-shandong-YunxiangNeural",
            "zh-CN-sichuan-YunxiNeural": "zh-CN-sichuan-YunxiNeural",
            "zh-CN-XiaochenMultilingualNeural": "zh-CN-XiaochenMultilingualNeural",
            "zh-CN-XiaochenNeural": "zh-CN-XiaochenNeural",
            "zh-CN-XiaohanNeural": "zh-CN-XiaohanNeural",
            "zh-CN-XiaomengNeural": "zh-CN-XiaomengNeural",
            "zh-CN-XiaomoNeural": "zh-CN-XiaomoNeural",
            "zh-CN-XiaoqiuNeural": "zh-CN-XiaoqiuNeural",
            "zh-CN-XiaorouNeural": "zh-CN-XiaorouNeural",
            "zh-CN-XiaoruiNeural": "zh-CN-XiaoruiNeural",
            "zh-CN-XiaoshuangNeural": "zh-CN-XiaoshuangNeural",
            "zh-CN-XiaoxiaoDialectsNeural": "zh-CN-XiaoxiaoDialectsNeural",
            "zh-CN-XiaoxiaoMultilingualNeural": "zh-CN-XiaoxiaoMultilingualNeural",
            "zh-CN-XiaoxiaoNeural": "zh-CN-XiaoxiaoNeural",
            "zh-CN-XiaoyanNeural": "zh-CN-XiaoyanNeural",
            "zh-CN-XiaoyiNeural": "zh-CN-XiaoyiNeural",
            "zh-CN-XiaoyouNeural": "zh-CN-XiaoyouNeural",
            "zh-CN-XiaoyuMultilingualNeural": "zh-CN-XiaoyuMultilingualNeural",
            "zh-CN-XiaozhenNeural": "zh-CN-XiaozhenNeural",
            "zh-CN-YunfengNeural": "zh-CN-YunfengNeural",
            "zh-CN-YunhaoNeural": "zh-CN-YunhaoNeural",
            "zh-CN-YunjianNeural": "zh-CN-YunjianNeural",
            "zh-CN-YunjieNeural": "zh-CN-YunjieNeural",
            "zh-CN-YunxiaNeural": "zh-CN-YunxiaNeural",
            "zh-CN-YunxiaoMultilingualNeural": "zh-CN-YunxiaoMultilingualNeural",
            "zh-CN-YunxiNeural": "zh-CN-YunxiNeural",
            "zh-CN-YunyangNeural": "zh-CN-YunyangNeural",
            "zh-CN-YunyeNeural": "zh-CN-YunyeNeural",
            "zh-CN-YunyiMultilingualNeural": "zh-CN-YunyiMultilingualNeural",
            "zh-CN-YunzeNeural": "zh-CN-YunzeNeural",
            "zh-HK-HiuGaaiNeural": "zh-HK-HiuGaaiNeural",
            "zh-HK-HiuMaanNeural": "zh-HK-HiuMaanNeural",
            "zh-HK-WanLungNeural": "zh-HK-WanLungNeural",
            "zh-TW-HsiaoChenNeural": "zh-TW-HsiaoChenNeural",
            "zh-TW-HsiaoYuNeural": "zh-TW-HsiaoYuNeural",
            "zh-TW-YunJheNeural": "zh-TW-YunJheNeural",
        }

        # 语速映射 (speed: 0.25 to +2.0 -> Edge TTS rate: -75% to +100%)
        self.speed_mapping = {
            0.25: "-75%",
            0.5: "-50%",
            0.75: "-25%",
            1.0: "+0%",
            1.25: "+25%",
            1.5: "+50%",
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
            2.0: "+100Hz",
        }

    def generate_speech(
        self, text, output_path, voice_type="female1", speed=1.0, pitch=1.0
    ):
        """生成语音"""
        import asyncio

        # 获取对应的Edge语音
        voice_name = self.voice_mapping.get(voice_type, "zh-CN-XiaoxiaoNeural")

        # 转换语速
        rate = self.speed_mapping.get(round(speed, 2), "+0%")
        # 转换音高
        pitch = self.pitch_mapping.get(round(pitch, 2), "+0Hz")

        async def async_generate():
            try:
                import edge_tts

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

        return asyncio.run(async_generate())

    def get_available_voices(self):
        """返回可用语音列表"""
        return [
            {"id": "female1", "name": "晓晓女声", "description": "年轻自然的女声"},
            {"id": "female2", "name": "晓伊女声", "description": "年轻活力的女声"},
            {"id": "female3", "name": "晓涵女声", "description": "温柔女声"},
            {"id": "male1", "name": "云扬男声", "description": "新闻风格男声"},
            {"id": "male2", "name": "云希男声", "description": "年轻风格男声"},
            {"id": "male3", "name": "云野男声", "description": "讲故事风格男声"},
        ]
