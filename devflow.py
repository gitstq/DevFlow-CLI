#!/usr/bin/env python3
"""
DevFlow-CLI - 轻量级开发者工作流智能编排引擎
Lightweight Developer Workflow Intelligence Engine
Zero Dependencies, Cross-Platform, TUI Dashboard
"""

import sys
import os
import json
import time
import re
import subprocess
import argparse
from datetime import datetime, timedelta
from pathlib import Path

__version__ = "1.0.0"
__author__ = "DevFlow Team"

# ============ 配置与数据存储 ============
CONFIG_DIR = Path.home() / ".devflow"
DATA_FILE = CONFIG_DIR / "sessions.json"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULT_CONFIG = {
    "pomodoro_duration": 25,
    "short_break": 5,
    "long_break": 15,
    "sessions_before_long_break": 4,
    "auto_start_break": False,
    "sound_enabled": True,
    "daily_goal_hours": 4,
    "projects": ["default"],
    "tags": ["coding", "debugging", "review", "learning", "meeting"]
}

# ============ 跨平台铃声 ============
def play_beep():
    """跨平台播放提示音"""
    try:
        if sys.platform == "darwin":
            os.system("afplay /System/Library/Sounds/Glass.aiff 2>/dev/null")
        elif sys.platform == "win32":
            import winsound
            winsound.MessageBeep()
        else:
            print("\a", end="", flush=True)
    except Exception:
        print("\a", end="", flush=True)

# ============ 数据持久化 ============
def ensure_config():
    """确保配置目录和文件存在"""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if not CONFIG_FILE.exists():
        save_json(CONFIG_FILE, DEFAULT_CONFIG)
    if not DATA_FILE.exists():
        save_json(DATA_FILE, {"sessions": [], "daily_stats": {}})

def load_json(path):
    """加载JSON文件"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_json(path, data):
    """保存JSON文件"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_config():
    """加载配置"""
    ensure_config()
    cfg = load_json(CONFIG_FILE)
    # 合并默认配置
    merged = DEFAULT_CONFIG.copy()
    merged.update(cfg)
    return merged

def load_data():
    """加载数据"""
    ensure_config()
    return load_json(DATA_FILE)

def save_data(data):
    """保存数据"""
    save_json(DATA_FILE, data)

# ============ TUI 渲染引擎 ============
class TUI:
    """轻量级终端UI渲染引擎"""
    
    COLORS = {
        "reset": "\033[0m",
        "bold": "\033[1m",
        "dim": "\033[2m",
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
        "cyan": "\033[96m",
        "white": "\033[97m",
        "bg_red": "\033[41m",
        "bg_green": "\033[42m",
        "bg_yellow": "\033[43m",
        "bg_blue": "\033[44m",
    }
    
    SYMBOLS = {
        "check": "✓",
        "cross": "✗",
        "arrow": "→",
        "bullet": "•",
        "star": "★",
        "fire": "🔥",
        "clock": "⏱️",
        "target": "🎯",
        "chart": "📊",
        "gear": "⚙️",
        "bell": "🔔",
        "coffee": "☕",
        "tomato": "🍅",
    }
    
    @classmethod
    def color(cls, text, color_name):
        """给文本添加颜色"""
        c = cls.COLORS.get(color_name, "")
        reset = cls.COLORS["reset"]
        return f"{c}{text}{reset}"
    
    @classmethod
    def clear(cls):
        """清屏"""
        os.system("cls" if sys.platform == "win32" else "clear")
    
    @classmethod
    def header(cls, title, subtitle=""):
        """渲染标题"""
        width = 60
        lines = [
            "",
            cls.color("=" * width, "cyan"),
            cls.color(f"  {title}", "bold"),
        ]
        if subtitle:
            lines.append(cls.color(f"  {subtitle}", "dim"))
        lines.append(cls.color("=" * width, "cyan"))
        lines.append("")
        return "\n".join(lines)
    
    @classmethod
    def box(cls, title, content, color="blue"):
        """渲染带边框的盒子"""
        width = 50
        lines = [
            cls.color(f"┌{'─' * (width - 2)}┐", color),
            cls.color(f"│ {title:<{width - 3}}│", color),
            cls.color(f"├{'─' * (width - 2)}┤", color),
        ]
        for line in content.split("\n"):
            lines.append(cls.color(f"│ {line:<{width - 3}}│", color))
        lines.append(cls.color(f"└{'─' * (width - 2)}┘", color))
        return "\n".join(lines)
    
    @classmethod
    def progress_bar(cls, current, total, width=30, filled="█", empty="░"):
        """渲染进度条"""
        ratio = current / total if total > 0 else 0
        filled_len = int(width * ratio)
        bar = filled * filled_len + empty * (width - filled_len)
        percent = ratio * 100
        color = "green" if percent >= 80 else "yellow" if percent >= 50 else "red"
        return f"[{cls.color(bar, color)}] {percent:.1f}%"
    
    @classmethod
    def menu_item(cls, key, text, desc=""):
        """渲染菜单项"""
        if desc:
            return f"  {cls.color(f'[{key}]', 'yellow')} {text} {cls.color(f'- {desc}', 'dim')}"
        return f"  {cls.color(f'[{key}]', 'yellow')} {text}"

# ============ 核心功能 ============
class PomodoroTimer:
    """番茄钟计时器"""
    
    def __init__(self, duration=25):
        self.duration = duration
        self.start_time = None
        self.paused = False
        self.paused_time = 0
    
    def start(self, project="default", tags=None):
        """开始番茄钟"""
        cfg = load_config()
        data = load_data()
        
        self.start_time = time.time()
        self.paused = False
        self.paused_time = 0
        
        session = {
            "id": int(time.time()),
            "project": project,
            "tags": tags or ["coding"],
            "duration": self.duration,
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "completed": False,
            "interruptions": 0
        }
        
        TUI.clear()
        print(TUI.header(
            f"{TUI.SYMBOLS['tomato']} 番茄钟专注模式",
            f"项目: {project} | 时长: {self.duration}分钟"
        ))
        
        total_seconds = self.duration * 60
        
        try:
            while True:
                if self.paused:
                    time.sleep(0.1)
                    continue
                
                elapsed = time.time() - self.start_time - self.paused_time
                remaining = max(0, total_seconds - elapsed)
                
                mins, secs = divmod(int(remaining), 60)
                
                # 渲染倒计时
                status_line = f"\r  {TUI.color(f'{mins:02d}:{secs:02d}', 'bold')} 剩余"
                progress = (total_seconds - remaining) / total_seconds
                bar = TUI.progress_bar(total_seconds - remaining, total_seconds, width=40)
                
                print(f"\r  {bar} {status_line}", end="", flush=True)
                
                if remaining <= 0:
                    break
                
                time.sleep(1)
            
            # 完成
            session["completed"] = True
            session["end_time"] = datetime.now().isoformat()
            data["sessions"].append(session)
            save_data(data)
            
            print("\n")
            print(TUI.color(f"  {TUI.SYMBOLS['check']} 番茄钟完成！", "green"))
            play_beep()
            
            # 显示统计
            self._show_session_summary(session)
            
        except KeyboardInterrupt:
            session["end_time"] = datetime.now().isoformat()
            session["completed"] = False
            data["sessions"].append(session)
            save_data(data)
            print(f"\n\n  {TUI.color('番茄钟已取消', 'yellow')}")
    
    def _show_session_summary(self, session):
        """显示会话摘要"""
        print(f"\n  {TUI.SYMBOLS['chart']} 本次记录:")
        print(f"    项目: {session['project']}")
        print(f"    标签: {', '.join(session['tags'])}")
        print(f"    时长: {session['duration']}分钟")
        print(f"    状态: {TUI.color('已完成', 'green') if session['completed'] else TUI.color('已中断', 'red')}")

class StatsDashboard:
    """统计仪表盘"""
    
    def show(self):
        """显示统计仪表盘"""
        data = load_data()
        cfg = load_config()
        sessions = data.get("sessions", [])
        
        TUI.clear()
        print(TUI.header(
            f"{TUI.SYMBOLS['chart']} DevFlow 统计仪表盘",
            f"数据时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        ))
        
        # 今日统计
        today = datetime.now().strftime("%Y-%m-%d")
        today_sessions = [s for s in sessions if s.get("start_time", "").startswith(today)]
        today_minutes = sum(s["duration"] for s in today_sessions if s.get("completed"))
        today_hours = today_minutes / 60
        
        print(f"\n  {TUI.SYMBOLS['target']} 今日专注 ({today})")
        print(f"    总时长: {TUI.color(f'{today_hours:.1f}', 'green')} 小时 / 目标 {cfg['daily_goal_hours']} 小时")
        goal_progress = min(today_hours / cfg["daily_goal_hours"], 1.0) if cfg["daily_goal_hours"] > 0 else 0
        print(f"    {TUI.progress_bar(goal_progress * 100, 100, width=40)}")
        print(f"    完成会话: {len([s for s in today_sessions if s.get('completed')])} 个")
        
        # 本周统计
        week_start = datetime.now() - timedelta(days=datetime.now().weekday())
        week_sessions = [
            s for s in sessions 
            if datetime.fromisoformat(s.get("start_time", "1970-01-01")) >= week_start
        ]
        week_minutes = sum(s["duration"] for s in week_sessions if s.get("completed"))
        week_hours = week_minutes / 60
        
        print(f"\n  {TUI.SYMBOLS['fire']} 本周专注")
        print(f"    总时长: {TUI.color(f'{week_hours:.1f}', 'green')} 小时")
        print(f"    完成会话: {len([s for s in week_sessions if s.get('completed')])} 个")
        
        # 项目分布
        print(f"\n  {TUI.SYMBOLS['gear']} 项目分布")
        project_stats = {}
        for s in sessions:
            if s.get("completed"):
                proj = s.get("project", "default")
                project_stats[proj] = project_stats.get(proj, 0) + s["duration"]
        
        for proj, mins in sorted(project_stats.items(), key=lambda x: -x[1])[:5]:
            hours = mins / 60
            bar_len = int(min(hours / max(project_stats.values(), 1) * 100, 20)) if project_stats else 0
            bar = "█" * bar_len
            print(f"    {proj:<20} {bar} {hours:.1f}h")
        
        # 历史趋势 (最近7天)
        print(f"\n  {TUI.SYMBOLS['chart']} 最近7天趋势")
        for i in range(6, -1, -1):
            day = datetime.now() - timedelta(days=i)
            day_str = day.strftime("%Y-%m-%d")
            day_sessions = [s for s in sessions if s.get("start_time", "").startswith(day_str) and s.get("completed")]
            day_mins = sum(s["duration"] for s in day_sessions)
            day_hours = day_mins / 60
            bar_len = int(min(day_hours / cfg["daily_goal_hours"] * 10, 20)) if cfg["daily_goal_hours"] > 0 else 0
            bar = "█" * bar_len
            day_label = "今天" if i == 0 else day.strftime("%a")
            print(f"    {day_label:<6} {bar} {day_hours:.1f}h")
        
        print("\n")
        input(f"  按 {TUI.color('Enter', 'yellow')} 返回主菜单...")

class ProjectManager:
    """项目管理器"""
    
    def list_projects(self):
        """列出所有项目"""
        cfg = load_config()
        TUI.clear()
        print(TUI.header(f"{TUI.SYMBOLS['gear']} 项目管理"))
        
        print(f"\n  {TUI.SYMBOLS['bullet']} 现有项目:")
        for i, proj in enumerate(cfg.get("projects", ["default"]), 1):
            print(f"    {i}. {proj}")
        
        print("\n")
        input(f"  按 {TUI.color('Enter', 'yellow')} 返回...")
    
    def add_project(self, name):
        """添加项目"""
        cfg = load_config()
        if name not in cfg["projects"]:
            cfg["projects"].append(name)
            save_json(CONFIG_FILE, cfg)
            print(f"  {TUI.SYMBOLS['check']} 项目 '{name}' 已添加")
        else:
            print(f"  {TUI.SYMBOLS['cross']} 项目 '{name}' 已存在")

class DevFlowCLI:
    """DevFlow CLI 主程序"""
    
    def __init__(self):
        ensure_config()
    
    def run(self):
        """运行交互式主菜单"""
        while True:
            TUI.clear()
            print(TUI.header(
                f"{TUI.SYMBOLS['tomato']} DevFlow-CLI v{__version__}",
                "轻量级开发者工作流智能编排引擎"
            ))
            
            print(f"\n  {TUI.color('主菜单', 'bold')}:\n")
            print(TUI.menu_item("1", "开始番茄钟", "启动专注计时器"))
            print(TUI.menu_item("2", "查看统计", "专注时间数据分析"))
            print(TUI.menu_item("3", "项目管理", "管理开发项目"))
            print(TUI.menu_item("4", "快速计时", "自定义时长计时"))
            print(TUI.menu_item("5", "数据导出", "导出JSON/CSV报告"))
            print(TUI.menu_item("6", "配置设置", "修改应用配置"))
            print(TUI.menu_item("0", "退出", "关闭应用"))
            
            print("\n")
            choice = input(f"  请选择 {TUI.color('[0-6]', 'yellow')}: ").strip()
            
            if choice == "1":
                self._start_pomodoro()
            elif choice == "2":
                StatsDashboard().show()
            elif choice == "3":
                self._manage_projects()
            elif choice == "4":
                self._quick_timer()
            elif choice == "5":
                self._export_data()
            elif choice == "6":
                self._settings()
            elif choice == "0":
                print(f"\n  {TUI.SYMBOLS['coffee']} 感谢使用 DevFlow-CLI!")
                break
            else:
                print(f"\n  {TUI.SYMBOLS['cross']} 无效选择")
                time.sleep(1)
    
    def _start_pomodoro(self):
        """启动番茄钟"""
        cfg = load_config()
        
        TUI.clear()
        print(TUI.header(f"{TUI.SYMBOLS['tomato']} 启动番茄钟"))
        
        # 选择项目
        projects = cfg.get("projects", ["default"])
        print(f"\n  {TUI.SYMBOLS['bullet']} 选择项目:")
        for i, proj in enumerate(projects, 1):
            print(f"    {i}. {proj}")
        print(f"    0. 默认 (default)")
        
        proj_choice = input(f"\n  选择项目 {TUI.color('[0-' + str(len(projects)) + ']', 'yellow')}: ").strip()
        if proj_choice.isdigit() and 1 <= int(proj_choice) <= len(projects):
            project = projects[int(proj_choice) - 1]
        else:
            project = "default"
        
        # 选择标签
        tags = cfg.get("tags", ["coding"])
        print(f"\n  {TUI.SYMBOLS['bullet']} 选择标签 (用逗号分隔):")
        print(f"    可用: {', '.join(tags)}")
        tag_input = input(f"  标签: ").strip()
        selected_tags = [t.strip() for t in tag_input.split(",") if t.strip()] or ["coding"]
        
        # 启动计时器
        timer = PomodoroTimer(cfg["pomodoro_duration"])
        timer.start(project=project, tags=selected_tags)
        
        input(f"\n  按 {TUI.color('Enter', 'yellow')} 继续...")
    
    def _manage_projects(self):
        """项目管理"""
        pm = ProjectManager()
        
        while True:
            TUI.clear()
            print(TUI.header(f"{TUI.SYMBOLS['gear']} 项目管理"))
            
            print(f"\n  {TUI.SYMBOLS['bullet']} 操作:")
            print(TUI.menu_item("1", "查看项目列表"))
            print(TUI.menu_item("2", "添加新项目"))
            print(TUI.menu_item("0", "返回主菜单"))
            
            print("\n")
            choice = input(f"  请选择 {TUI.color('[0-2]', 'yellow')}: ").strip()
            
            if choice == "1":
                pm.list_projects()
            elif choice == "2":
                name = input(f"  项目名称: ").strip()
                if name:
                    pm.add_project(name)
                    time.sleep(1)
            elif choice == "0":
                break
    
    def _quick_timer(self):
        """快速计时"""
        TUI.clear()
        print(TUI.header(f"{TUI.SYMBOLS['clock']} 快速计时"))
        
        duration = input(f"\n  输入时长 (分钟, 默认25): ").strip()
        try:
            duration = int(duration) if duration else 25
        except ValueError:
            duration = 25
        
        project = input(f"  项目名称 (默认default): ").strip() or "default"
        
        timer = PomodoroTimer(duration)
        timer.start(project=project)
        
        input(f"\n  按 {TUI.color('Enter', 'yellow')} 继续...")
    
    def _export_data(self):
        """导出数据"""
        data = load_data()
        
        TUI.clear()
        print(TUI.header(f"{TUI.SYMBOLS['chart']} 数据导出"))
        
        print(f"\n  {TUI.SYMBOLS['bullet']} 导出格式:")
        print(TUI.menu_item("1", "JSON格式"))
        print(TUI.menu_item("2", "CSV格式"))
        print(TUI.menu_item("0", "取消"))
        
        print("\n")
        choice = input(f"  请选择 {TUI.color('[0-2]', 'yellow')}: ").strip()
        
        if choice == "1":
            export_path = CONFIG_DIR / f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            save_json(export_path, data)
            print(f"\n  {TUI.SYMBOLS['check']} 已导出到: {export_path}")
        elif choice == "2":
            self._export_csv(data)
        
        input(f"\n  按 {TUI.color('Enter', 'yellow')} 继续...")
    
    def _export_csv(self, data):
        """导出CSV"""
        sessions = data.get("sessions", [])
        export_path = CONFIG_DIR / f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        with open(export_path, "w", encoding="utf-8") as f:
            f.write("id,project,tags,duration,start_time,end_time,completed\n")
            for s in sessions:
                tags = "|".join(s.get("tags", []))
                f.write(f"{s.get('id')},{s.get('project','')},\"{tags}\",{s.get('duration',0)},{s.get('start_time','')},{s.get('end_time','')},{s.get('completed',False)}\n")
        
        print(f"\n  {TUI.SYMBOLS['check']} CSV已导出到: {export_path}")
    
    def _settings(self):
        """配置设置"""
        cfg = load_config()
        
        while True:
            TUI.clear()
            print(TUI.header(f"{TUI.SYMBOLS['gear']} 配置设置"))
            
            print(f"\n  当前配置:")
            print(f"    番茄钟时长: {cfg['pomodoro_duration']} 分钟")
            print(f"    短休息: {cfg['short_break']} 分钟")
            print(f"    长休息: {cfg['long_break']} 分钟")
            print(f"    长休息间隔: {cfg['sessions_before_long_break']} 个番茄钟")
            print(f"    每日目标: {cfg['daily_goal_hours']} 小时")
            
            print(f"\n  {TUI.SYMBOLS['bullet']} 操作:")
            print(TUI.menu_item("1", "修改番茄钟时长"))
            print(TUI.menu_item("2", "修改每日目标"))
            print(TUI.menu_item("3", "管理标签"))
            print(TUI.menu_item("0", "返回主菜单"))
            
            print("\n")
            choice = input(f"  请选择 {TUI.color('[0-3]', 'yellow')}: ").strip()
            
            if choice == "1":
                val = input(f"  新时长 (分钟): ").strip()
                if val.isdigit():
                    cfg["pomodoro_duration"] = int(val)
                    save_json(CONFIG_FILE, cfg)
                    print(f"  {TUI.SYMBOLS['check']} 已更新")
                    time.sleep(1)
            elif choice == "2":
                val = input(f"  新目标 (小时): ").strip()
                try:
                    cfg["daily_goal_hours"] = float(val)
                    save_json(CONFIG_FILE, cfg)
                    print(f"  {TUI.SYMBOLS['check']} 已更新")
                    time.sleep(1)
                except ValueError:
                    pass
            elif choice == "3":
                print(f"\n  当前标签: {', '.join(cfg.get('tags', []))}")
                new_tag = input(f"  添加新标签: ").strip()
                if new_tag and new_tag not in cfg["tags"]:
                    cfg["tags"].append(new_tag)
                    save_json(CONFIG_FILE, cfg)
                    print(f"  {TUI.SYMBOLS['check']} 已添加")
                    time.sleep(1)
            elif choice == "0":
                break

def main():
    """主入口"""
    parser = argparse.ArgumentParser(
        description="DevFlow-CLI - 轻量级开发者工作流智能编排引擎",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s                          启动交互式菜单
  %(prog)s --start                  快速开始番茄钟
  %(prog)s --stats                  查看统计仪表盘
  %(prog)s --timer 30               启动30分钟计时器
  %(prog)s --project myapp          指定项目开始番茄钟
        """
    )
    
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--start", action="store_true", help="快速开始番茄钟")
    parser.add_argument("--stats", action="store_true", help="查看统计")
    parser.add_argument("--timer", type=int, metavar="MIN", help="自定义时长计时器")
    parser.add_argument("--project", type=str, default="default", help="指定项目")
    parser.add_argument("--tags", type=str, default="coding", help="标签 (逗号分隔)")
    parser.add_argument("--export", choices=["json", "csv"], help="导出数据")
    
    args = parser.parse_args()
    
    cli = DevFlowCLI()
    
    if args.start:
        timer = PomodoroTimer(load_config().get("pomodoro_duration", 25))
        timer.start(project=args.project, tags=args.tags.split(","))
    elif args.stats:
        StatsDashboard().show()
    elif args.timer:
        timer = PomodoroTimer(args.timer)
        timer.start(project=args.project, tags=args.tags.split(","))
    elif args.export:
        data = load_data()
        if args.export == "json":
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            sessions = data.get("sessions", [])
            print("id,project,tags,duration,start_time,end_time,completed")
            for s in sessions:
                tags = "|".join(s.get("tags", []))
                print(f"{s.get('id')},{s.get('project','')},\"{tags}\",{s.get('duration',0)},{s.get('start_time','')},{s.get('end_time','')},{s.get('completed',False)}")
    else:
        cli.run()

if __name__ == "__main__":
    main()
