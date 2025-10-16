import pyttsx3
import os
import logging


class TTSService:
    def __init__(self):
        self.engine = None
        self.logger = logging.getLogger(__name__)
        self.init_engine()

    def init_engine(self):
        """初始化TTS引擎"""
        try:
            self.engine = pyttsx3.init()

            # 获取可用的语音
            voices = self.engine.getProperty("voices")
            self.logger.info(f"可用的语音数量: {len(voices)}")

            for voice in voices:
                self.logger.info(
                    f"语音: {voice.name}, ID: {voice.id}, 语言: {voice.languages}"
                )

        except Exception as e:
            self.logger.error(f"初始化TTS引擎失败: {e}")
            self.engine = None

    def generate_audio(
        self, text, output_path, voice_type="female", speed=1.0, pitch=1.0
    ):
        """生成音频文件"""
        if not self.engine:
            self.init_engine()
            if not self.engine:
                return False

        try:
            # 设置语音属性
            voices = self.engine.getProperty("voices")

            # 根据voice_type选择语音
            if voice_type == "female" and len(voices) > 0:
                # 尝试找到女声
                for voice in voices:
                    if "huihui" in voice.name.lower():
                        self.engine.setProperty("voice", voice.id)
                        break
            elif voice_type == "male" and len(voices) > 1:
                # 尝试找到男声
                for voice in voices:
                    if "kangkang" in voice.name.lower():
                        self.engine.setProperty("voice", voice.id)
                        break

            else:
                # 使用默认语音
                if len(voices) > 0:
                    self.engine.setProperty("voice", voices[0].id)

            # 设置语速 [0-2]
            self.engine.setProperty("rate", 150 * speed)  # 默认150

            # 设置音调 [0-2]
            self.engine.setProperty("volume", 0.8)  # 音量 [0-1]

            # 保存到文件
            self.engine.save_to_file(text, output_path)
            self.engine.runAndWait()

            # 检查文件是否生成成功
            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                print(f"音频文件生成成功: {output_path}")
                return True
            else:
                print(f"音频文件生成失败: {output_path}")
                return False

        except Exception as e:
            print(f"生成音频时出错: {e}")
            return False

    def get_available_voices(self):
        """获取可用的语音列表"""
        if not self.engine:
            self.init_engine()

        voices_info = []
        if self.engine:
            voices = self.engine.getProperty("voices")
            for i, voice in enumerate(voices):
                voices_info.append(
                    {
                        "id": i,
                        "name": voice.name,
                        "gender": (
                            "female" if "female" in voice.name.lower() else "male"
                        ),
                        "languages": voice.languages,
                    }
                )

        return voices_info
