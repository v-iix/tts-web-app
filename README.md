# 文本转语音Web应用

一个基于Flask和React的文本转语音(Text-to-Speech)Web应用，使用Edge TTS API实现高质量语音合成。

## 功能特性

- ✅ 文本输入与字数统计
- ✅ 多语言语音选择（中文、日语、韩语等）
- ✅ 语速调节（0.25x - 2.0x）
- ✅ 音调调节（0.25x - 2.0x）
- ✅ 实时加载状态显示
- ✅ 音频播放与下载
- ✅ 响应式设计，支持多种设备

## 技术栈

### 后端

- **Flask**: Python Web框架，提供RESTful API
- **Waitress**: 生产环境WSGI服务器
- **Edge TTS**: 微软Edge Text-to-Speech API
- **MySQL**: 关系型数据库，存储TTS请求记录
- **SQLAlchemy**: ORM工具，用于数据库操作
- **Python**: 后端开发语言

### 前端

- **React**: JavaScript框架，构建用户界面

## 环境要求

- Python 3.7+
- Node.js 14+
- npm 6+
- MySQL 5.7+

## 安装与配置

### 1. 克隆项目

```bash
git clone https://github.com/v-iix/tts-web-app.git
cd tts-web-app
```

### 2. 配置环境变量

创建 `tts-web-app\.env` 文件，添加以下配置：

```env
# MySQL 数据库配置
MYSQL_HOST= 你的MySQL主机地址
MYSQL_PORT=3306
MYSQL_USER=你的MySQL用户名
MYSQL_PASSWORD=你的MySQL密码
MYSQL_DB=tts


# 应用启动配置
Host=你的服务器IP地址
PORT=8000


```

### 3. 创建tts数据库

使用MySQL客户端创建名为 `tts` 的数据库：

```sql
CREATE DATABASE IF NOT EXISTS tts;
```

### 4. 安装后端依赖

```bash
pip install -r requirements.txt
```

### 5. 在tts数据库中自动创建tts表

```bash
cd tts-web-app
python app.py
```

### 6. 安装前端依赖

```bash
cd tts-react
npm install
```

### 7. 修改前端API地址

创建 `tts-web-app\tts-react\.env` 文件，添加以下配置：

```env
REACT_APP_API_URL=你的服务器IP地址:8000
```

## 运行项目

### 开发模式

1. 启动后端服务：

```bash
flask run
```

2. 启动前端开发服务器（用于前端开发）：

```bash
cd tts-react
npm start
```

3. 访问应用：
   - 后端服务：http://localhost:5000
   - 前端开发服务器：http://localhost:3000（仅前端开发时使用）

### 生产模式

1. 打包并构建react项目：

   进入tts-react目录：

```bash
npm run build:prod
```

2. 将tts-react\build目录中的打包文件复制到tts-web-app\react-build目录：

3. 启动生产环境服务器：

```bash
python run_production.py
```

应用将在 http://你的服务器IP地址:8000 启动。

## 使用说明

1. **文本输入**：在文本框中输入要转换为语音的内容。
2. **语音设置**：
   - 选择语音分类（全部、中文、日语、韩语）。原计划引入中文翻译英文的离线模型，由于开发主机性能有限，未满足模型加载需求，因此语音分类中未包含英文选项。
   - 选择具体语音类型
   - 调节语速（0.25x - 2.0x）
   - 调节音调（0.25x - 2.0x）

3. **生成语音**：点击"生成语音"按钮，等待音频生成完成。
4. **播放与下载**：音频生成完成后，可在线播放或下载MP3文件。
5. **重置**：点击"重置"按钮，清空所有设置和生成的音频。
