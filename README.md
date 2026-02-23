# 🌤️ Weather CLI Tool - 天气查询工具

一个简单易用的命令行和 Web UI 双版本天气查询工具。

## ✨ 项目介绍

本项目提供两种使用方式：

- **CLI 版本**: 轻量级命令行工具，适合终端用户
- **Web UI 版本**: 现代美观的 Web 界面，适合浏览器访问

## 🛠️ 功能特性

- 🌤️ 查询任意城市天气（支持中文和英文城市名）
- 📊 显示温度、湿度、风速、天气状况
- 📜 历史查询记录（自动保存最近20条，CLI版本）
- 🔄 使用 Open-Meteo 免费 API，无需 API 密钥
- 🌍 支持全球城市查询
- 🎨 支持浅色/深色主题（Web UI版本）

## 🏗️ 技术栈

### CLI 版本
- **Python 3** - 编程语言
- **requests** - HTTP 请求库

### Web UI 版本
- **Vue 3** - 渐进式前端框架
- **Vite** - 构建工具
- **Tailwind CSS** - 原子化 CSS 框架
- **Pinia** - 状态管理
- **Axios** - HTTP 客户端
- **Lucide Vue** - 图标库

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd openClaw-test-prj
```

### 2. 安装依赖

#### CLI 版本
```bash
pip install -r requirements.txt
```

#### Web UI 版本
```bash
cd web
npm install
```

## 📖 使用方法

### CLI 版本

#### 查询天气
```bash
python weather.py 北京
python weather.py Shanghai
python weather.py "New York"
python weather.py Tokyo
```

#### 查看帮助
```bash
python weather.py --help
```

#### 查看历史记录
```bash
python weather.py --history
python weather.py -H
```

#### 清除历史记录
```bash
python weather.py --clear
```

### Web UI 版本

#### 启动开发服务器
```bash
cd web
npm run dev
```

#### 构建生产版本
```bash
cd web
npm run build
```

#### 预览生产版本
```bash
cd web
npm run preview
```

## 📱 运行命令汇总

| 命令 | 说明 |
|------|------|
| `python weather.py <城市>` | 查询指定城市天气 |
| `python weather.py --history` | 查看历史记录 |
| `python weather.py --clear` | 清除历史记录 |
| `python weather.py --help` | 查看帮助 |
| `cd web && npm run dev` | 启动 Web UI 开发服务器 |
| `cd web && npm run build` | 构建 Web UI 生产版本 |

## 📊 输出示例

### CLI 输出
```
🔍 正在查询 北京 天气...

🌤️  北京 天气查询结果
================================
🌡️  温度: 15°C
🌥️  天气: 晴
💧  湿度: 45%
💨  风速: 12 km/h
⏰  查询时间: 2024-01-15 14:30:00
================================
```

### 历史记录输出
```
📜 历史查询记录
==================================================
 1. 北京        | 15°C | 晴    | 01-15 14:30
 2. Shanghai   | 18°C | 多云  | 01-14 09:15
 3. Tokyo      | 12°C | 小雨  | 01-13 20:45
==================================================
```

## 🔌 API 说明

本项目使用 [Open-Meteo](https://open-meteo.com/) 免费天气 API，无需注册 API 密钥。

### 使用的 API 端点

1. **地理编码 API** - 获取城市经纬度
   - URL: `https://geocoding-api.open-meteo.com/v1/search`
   - 参数: `name` (城市名), `language` (语言), `count` (返回数量)

2. **天气预报 API** - 获取实时天气数据
   - URL: `https://api.open-meteo.com/v1/forecast`
   - 参数: 
     - `latitude` / `longitude` - 经纬度
     - `current` - 当前天气参数 (temperature_2m, relative_humidity_2m, weather_code, wind_speed_10m)
     - `timezone` - 时区 (auto)

### 数据说明

| 字段 | 说明 |
|------|------|
| temperature_2m | 当前温度 (°C) |
| relative_humidity_2m | 相对湿度 (%) |
| weather_code | 天气代码 (WMO标准) |
| wind_speed_10m | 风速 (km/h) |

更多 API 详情请参考 [Open-Meteo Documentation](https://open-meteo.com/en/docs)。

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. **Fork** 本仓库
2. 创建您的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交您的更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 **Pull Request**

### 注意事项

- 请确保代码风格一致
- 添加新功能时请更新文档
- 测试通过后再提交 PR

## 📄 许可证

MIT License
