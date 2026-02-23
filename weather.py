#!/usr/bin/env python3
"""
Weather CLI Tool - 命令行天气查询工具
使用 Open-Meteo 免费API，无需API密钥
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime
from urllib.parse import quote

import requests

# 配置
HISTORY_FILE = "history.json"
API_BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_BASE_URL = "https://api.open-meteo.com/v1/forecast"


def get_geocoding(city: str) -> dict:
    """获取城市经纬度"""
    params = {
        "name": city,
        "count": 1,
        "language": "zh",
        "format": "json"
    }
    response = requests.get(API_BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    
    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"未找到城市: {city}")
    
    return data["results"][0]


def get_weather(lat: float, lon: float) -> dict:
    """获取天气数据"""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "timezone": "auto"
    }
    response = requests.get(WEATHER_BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def weather_code_to_desc(code: int) -> str:
    """将天气代码转换为中文描述"""
    weather_map = {
        0: "晴",
        1: "晴间多云",
        2: "多云",
        3: "阴",
        45: "雾",
        48: "雾凇",
        51: "小毛毛雨",
        53: "中毛毛雨",
        55: "大毛毛雨",
        56: "冻毛毛雨",
        57: "重冻毛毛雨",
        61: "小雨",
        63: "中雨",
        65: "大雨",
        66: "小冻雨",
        67: "大冻雨",
        71: "小雪",
        73: "中雪",
        75: "大雪",
        77: "雪粒",
        80: "小阵雨",
        81: "中阵雨",
        82: "大阵雨",
        85: "小阵雪",
        86: "大阵雪",
        95: "雷暴",
        96: "雷暴+小冰雹",
        99: "雷暴+大冰雹",
    }
    return weather_map.get(code, "未知")


def format_weather(weather_data: dict, city: str) -> str:
    """格式化天气输出"""
    current = weather_data["current"]
    timezone = weather_data["timezone"]
    
    temp = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    weather_code = current["weather_code"]
    wind_speed = current["wind_speed_10m"]
    weather_desc = weather_code_to_desc(weather_code)
    
    # 获取时区偏移
    tz_offset = datetime.now().astimezone().strftime('%z')
    tz_formatted = f"UTC{tz_offset[:3]}:{tz_offset[3:]}"
    
    output = f"""
🌤️  {city} 天气查询结果
================================
🌡️  温度: {temp}°C
🌥️  天气: {weather_desc}
💧  湿度: {humidity}%
💨  风速: {wind_speed} km/h
⏰  查询时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================
"""
    return output


def load_history() -> list:
    """加载历史记录"""
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_history(history: list):
    """保存历史记录"""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def add_to_history(city: str, weather_data: dict):
    """添加查询记录"""
    history = load_history()
    
    current = weather_data["current"]
    record = {
        "city": city,
        "temperature": current["temperature_2m"],
        "weather": weather_code_to_desc(current["weather_code"]),
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "timestamp": datetime.now().isoformat()
    }
    
    # 去重：如果最近一条记录是同一城市，则更新
    if history and history[0].get("city") == city:
        history[0] = record
    else:
        history.insert(0, record)
    
    # 只保留最近20条记录
    history = history[:20]
    save_history(history)


def show_history():
    """显示历史记录"""
    history = load_history()
    
    if not history:
        print("📜 暂无历史查询记录")
        return
    
    print("\n📜 历史查询记录")
    print("=" * 50)
    for i, record in enumerate(history, 1):
        time_str = datetime.fromisoformat(record["timestamp"]).strftime("%m-%d %H:%M")
        print(f"{i:2d}. {record['city']:12s} | {record['temperature']}°C | {record['weather']} | {time_str}")
    print("=" * 50)


def clear_history():
    """清除历史记录"""
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
        print("✅ 历史记录已清除")


def query_weather(city: str):
    """查询天气主函数"""
    try:
        print(f"🔍 正在查询 {city} 天气...")
        
        # 获取城市经纬度
        geo_data = get_geocoding(city)
        lat = geo_data["latitude"]
        lon = geo_data["longitude"]
        city_name = geo_data.get("name", city)
        country = geo_data.get("country", "")
        
        # 如果国家不是中国，城市名加上国家
        if country and country != "China":
            city_name = f"{city_name}, {country}"
        
        # 获取天气数据
        weather_data = get_weather(lat, lon)
        
        # 格式化输出
        print(format_weather(weather_data, city_name))
        
        # 保存到历史记录
        add_to_history(city_name, weather_data)
        
    except requests.exceptions.RequestException as e:
        print(f"❌ 网络错误: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"❌ {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="🌤️ 天气查询CLI工具 - 使用 Open-Meteo API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python weather.py 北京
  python weather.py Shanghai
  python weather.py "New York" --history
  python weather.py --clear
        """
    )
    parser.add_argument("city", nargs="?", help="要查询的城市名称")
    parser.add_argument("-H", "--history", action="store_true", help="显示历史查询记录")
    parser.add_argument("--clear", action="store_true", help="清除历史记录")
    
    args = parser.parse_args()
    
    if args.clear:
        clear_history()
    elif args.history:
        show_history()
    elif args.city:
        query_weather(args.city)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
