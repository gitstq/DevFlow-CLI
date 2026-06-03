<div align="center">

# 🍅 DevFlow-CLI

**轻量级开发者工作流智能编排引擎**

*Lightweight Developer Workflow Intelligence Engine*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange)]()

[English](#english) · [简体中文](#简体中文) · [繁體中文](#繁體中文)

</div>

---

<a name="简体中文"></a>
## 🎉 项目介绍

**DevFlow-CLI** 是一款专为开发者打造的轻量级终端工作流智能编排引擎。灵感来源于 Gitdoro、Focusd 等优秀的时间管理工具，但我们做了深度差异化优化：

- **零依赖**：纯 Python 标准库实现，无需安装任何第三方包
- **TUI 仪表盘**：精美的终端交互界面，进度条、彩色输出、菜单导航
- **项目化管理**：支持多项目分类追踪，精准定位时间投入
- **数据自主**：所有数据本地存储（JSON/CSV），完全掌控你的隐私
- **跨平台**：Windows、macOS、Linux 全平台支持

### 解决的核心痛点

1. 开发者频繁切换上下文，难以保持深度专注
2. 多项目并行时，无法清晰了解时间分配
3. 现有工具要么太重（Electron），要么功能单一
4. 数据隐私担忧，不希望时间记录上传到云端

---

## ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 🍅 **番茄钟专注** | 可自定义时长的番茄钟计时器，支持项目绑定 |
| 📊 **TUI 仪表盘** | 实时统计今日/本周专注时长，可视化进度条 |
| 📁 **多项目管理** | 无限项目分类，标签系统，精准追踪投入 |
| 📈 **趋势分析** | 最近7天专注趋势图，助力习惯养成 |
| 📤 **数据导出** | 支持 JSON/CSV 格式导出，方便进一步分析 |
| ⚙️ **灵活配置** | 番茄时长、休息间隔、每日目标均可自定义 |
| 🔔 **完成提醒** | 跨平台提示音，专注结束即时通知 |
| 🎯 **目标追踪** | 每日专注目标进度条，可视化激励 |

---

## 🚀 快速开始

### 环境要求

- **Python** >= 3.8
- 操作系统：Windows / macOS / Linux

### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/DevFlow-CLI.git
cd DevFlow-CLI

# 2. 直接运行（零依赖，无需安装）
python devflow.py

# 3. 可选：安装到系统路径
pip install -e .
# 安装后可直接使用 devflow 命令
devflow
```

### 一键运行命令

```bash
# 启动交互式菜单
python devflow.py

# 快速开始番茄钟（默认25分钟）
python devflow.py --start

# 查看统计仪表盘
python devflow.py --stats

# 自定义时长计时器
python devflow.py --timer 30 --project myapp --tags coding,debug

# 导出数据
python devflow.py --export json
python devflow.py --export csv
```

---

## 📖 详细使用指南

### 交互式菜单

启动后你会看到主菜单：

```
============================================================
  🍅 DevFlow-CLI v1.0.0
  轻量级开发者工作流智能编排引擎
============================================================

  主菜单:

  [1] 开始番茄钟 - 启动专注计时器
  [2] 查看统计 - 专注时间数据分析
  [3] 项目管理 - 管理开发项目
  [4] 快速计时 - 自定义时长计时
  [5] 数据导出 - 导出JSON/CSV报告
  [6] 配置设置 - 修改应用配置
  [0] 退出 - 关闭应用

  请选择 [0-6]:
```

### 番茄钟使用流程

1. 选择 `[1] 开始番茄钟`
2. 选择或输入项目名称
3. 选择标签（如 coding, debugging, review）
4. 专注工作，终端显示实时倒计时和进度条
5. 完成后自动记录，播放提示音

### 统计仪表盘

```
  🎯 今日专注 (2026-06-03)
    总时长: 3.5 小时 / 目标 4 小时
    [██████████████████████░░░░░░░░] 87.5%
    完成会话: 7 个

  🔥 本周专注
    总时长: 18.2 小时
    完成会话: 32 个

  ⚙️ 项目分布
    myapp                ████████ 8.5h
    docs                 ████     4.2h
    learning             ██       2.1h
```

### 配置文件

配置文件位于 `~/.devflow/config.json`：

```json
{
  "pomodoro_duration": 25,
  "short_break": 5,
  "long_break": 15,
  "sessions_before_long_break": 4,
  "daily_goal_hours": 4,
  "projects": ["default", "myapp"],
  "tags": ["coding", "debugging", "review", "learning", "meeting"]
}
```

---

## 💡 设计思路与迭代规划

### 技术选型原因

- **纯标准库**：最大化兼容性，零安装成本，单文件即可运行
- **JSON 存储**：人类可读，便于版本控制和手动编辑
- **ANSI 色彩**：广泛兼容现代终端，无需 ncurses 依赖

### 后续迭代计划

- [ ] 休息提醒与强制休息模式
- [ ] 会话中断原因记录
- [ ] 周/月/年报表面板
- [ ] 数据同步（可选 WebDAV）
- [ ] 插件系统支持自定义扩展

---

## 📦 打包与部署

### 本地开发

```bash
# 语法检查
python -m py_compile devflow.py

# 运行测试
make test

# 清理构建产物
make clean
```

### 构建发布包

```bash
# 构建 wheel 包
python setup.py sdist bdist_wheel

# 或使用 Makefile
make build
```

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

- 提交规范：遵循 [Angular 提交规范](https://github.com/angular/angular/blob/main/CONTRIBUTING.md)
- 代码风格：PEP 8
- 测试要求：确保所有功能通过自测

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

<a name="繁體中文"></a>
## 🎉 專案介紹

**DevFlow-CLI** 是一款專為開發者打造的輕量級終端工作流智能編排引擎。靈感來源於 Gitdoro、Focusd 等優秀的時間管理工具，但我們做了深度差異化優化：

- **零依賴**：純 Python 標準庫實現，無需安裝任何第三方套件
- **TUI 儀表板**：精美的終端互動介面，進度條、彩色輸出、選單導航
- **專案化管理**：支援多專案分類追蹤，精準定位時間投入
- **資料自主**：所有資料本地儲存（JSON/CSV），完全掌控你的隱私
- **跨平台**：Windows、macOS、Linux 全平台支援

### 解決的核心痛點

1. 開發者頻繁切換上下文，難以保持深度專注
2. 多專案並行時，無法清晰了解時間分配
3. 現有工具要么太重（Electron），要么功能單一
4. 資料隱私擔憂，不希望時間記錄上傳到雲端

---

## ✨ 核心特性

| 特性 | 說明 |
|------|------|
| 🍅 **番茄鐘專注** | 可自訂時長的番茄鐘計時器，支援專案綁定 |
| 📊 **TUI 儀表板** | 即時統計今日/本週專注時長，可視化進度條 |
| 📁 **多專案管理** | 無限專案分類，標籤系統，精準追蹤投入 |
| 📈 **趨勢分析** | 最近7天專注趨勢圖，助力習慣養成 |
| 📤 **資料匯出** | 支援 JSON/CSV 格式匯出，方便進一步分析 |
| ⚙️ **靈活配置** | 番茄時長、休息間隔、每日目標均可自訂 |
| 🔔 **完成提醒** | 跨平台提示音，專注結束即時通知 |
| 🎯 **目標追蹤** | 每日專注目標進度條，可視化激勵 |

---

## 🚀 快速開始

### 環境要求

- **Python** >= 3.8
- 作業系統：Windows / macOS / Linux

### 安裝步驟

```bash
# 1. 克隆倉庫
git clone https://github.com/gitstq/DevFlow-CLI.git
cd DevFlow-CLI

# 2. 直接運行（零依賴，無需安裝）
python devflow.py

# 3. 可選：安裝到系統路徑
pip install -e .
# 安裝後可直接使用 devflow 命令
devflow
```

### 一鍵運行命令

```bash
# 啟動互動式選單
python devflow.py

# 快速開始番茄鐘（預設25分鐘）
python devflow.py --start

# 查看統計儀表板
python devflow.py --stats

# 自訂時長計時器
python devflow.py --timer 30 --project myapp --tags coding,debug

# 匯出資料
python devflow.py --export json
python devflow.py --export csv
```

---

## 📖 詳細使用指南

### 互動式選單

啟動後你會看到主選單，使用數字鍵選擇功能。

### 番茄鐘使用流程

1. 選擇 `[1] 開始番茄鐘`
2. 選擇或輸入專案名稱
3. 選擇標籤（如 coding, debugging, review）
4. 專注工作，終端顯示即時倒計時和進度條
5. 完成後自動記錄，播放提示音

### 統計儀表板

顯示今日/本週專注時長、專案分佈、7天趨勢圖等完整數據。

### 設定檔

設定檔位於 `~/.devflow/config.json`，可自訂各項參數。

---

## 💡 設計思路與迭代規劃

### 技術選型原因

- **純標準庫**：最大化相容性，零安裝成本，單檔案即可運行
- **JSON 儲存**：人類可讀，便於版本控制和手動編輯
- **ANSI 色彩**：廣泛相容現代終端，無需 ncurses 依賴

### 後續迭代計劃

- [ ] 休息提醒與強制休息模式
- [ ] 會話中斷原因記錄
- [ ] 週/月/年報表面板
- [ ] 資料同步（可選 WebDAV）
- [ ] 外掛系統支援自訂擴展

---

## 📦 打包與部署

### 本地開發

```bash
# 語法檢查
python -m py_compile devflow.py

# 清理建構產物
make clean
```

### 建構發布包

```bash
# 建構 wheel 包
python setup.py sdist bdist_wheel
```

---

## 🤝 貢獻指南

歡迎提交 Issue 和 Pull Request！

- 提交規範：遵循 Angular 提交規範
- 代碼風格：PEP 8

---

## 📄 開源協議

本專案採用 MIT License 開源協議。

---

<a name="english"></a>
## 🎉 Project Introduction

**DevFlow-CLI** is a lightweight terminal-based developer workflow intelligence engine. Inspired by excellent time management tools like Gitdoro and Focusd, we've made deep differentiated optimizations:

- **Zero Dependencies**: Pure Python standard library, no third-party packages needed
- **TUI Dashboard**: Beautiful terminal interactive interface with progress bars, colored output, menu navigation
- **Project Management**: Multi-project categorization for precise time tracking
- **Data Ownership**: All data stored locally (JSON/CSV), full privacy control
- **Cross-Platform**: Windows, macOS, Linux fully supported

### Core Pain Points Solved

1. Developers frequently context-switch, making deep focus difficult
2. When juggling multiple projects, time allocation becomes unclear
3. Existing tools are either too heavy (Electron) or too simplistic
4. Privacy concerns about uploading time tracking data to the cloud

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🍅 **Pomodoro Timer** | Customizable focus timer with project binding |
| 📊 **TUI Dashboard** | Real-time daily/weekly focus stats with visual progress bars |
| 📁 **Multi-Project** | Unlimited project categories with tag system |
| 📈 **Trend Analysis** | 7-day focus trend visualization for habit building |
| 📤 **Data Export** | JSON/CSV export for further analysis |
| ⚙️ **Flexible Config** | Customizable timer duration, break intervals, daily goals |
| 🔔 **Completion Alert** | Cross-platform beep notification when focus ends |
| 🎯 **Goal Tracking** | Daily focus goal progress bar for visual motivation |

---

## 🚀 Quick Start

### Requirements

- **Python** >= 3.8
- OS: Windows / macOS / Linux

### Installation

```bash
# 1. Clone repository
git clone https://github.com/gitstq/DevFlow-CLI.git
cd DevFlow-CLI

# 2. Run directly (zero dependencies, no installation needed)
python devflow.py

# 3. Optional: Install to system path
pip install -e .
# Then use directly: devflow
```

### One-Click Commands

```bash
# Launch interactive menu
python devflow.py

# Quick start pomodoro (default 25 min)
python devflow.py --start

# View stats dashboard
python devflow.py --stats

# Custom timer
python devflow.py --timer 30 --project myapp --tags coding,debug

# Export data
python devflow.py --export json
python devflow.py --export csv
```

---

## 📖 Detailed Usage Guide

### Interactive Menu

Launch to see the main menu with numbered options.

### Pomodoro Workflow

1. Select `[1] Start Pomodoro`
2. Choose or enter project name
3. Select tags (e.g., coding, debugging, review)
4. Focus while terminal shows live countdown and progress bar
5. Auto-recorded on completion with notification sound

### Stats Dashboard

Displays today's/this week's focus time, project distribution, 7-day trends.

### Configuration

Config file at `~/.devflow/config.json` - customize all parameters.

---

## 💡 Design Philosophy & Roadmap

### Technical Choices

- **Pure Standard Library**: Maximum compatibility, zero install cost, single-file runnable
- **JSON Storage**: Human-readable, version-control friendly
- **ANSI Colors**: Widely compatible with modern terminals, no ncurses needed

### Future Roadmap

- [ ] Break reminders and enforced rest mode
- [ ] Session interruption reason logging
- [ ] Weekly/monthly/yearly report panels
- [ ] Optional WebDAV data sync
- [ ] Plugin system for custom extensions

---

## 📦 Packaging & Deployment

### Local Development

```bash
# Syntax check
python -m py_compile devflow.py

# Clean build artifacts
make clean
```

### Build Release

```bash
# Build wheel package
python setup.py sdist bdist_wheel
```

---

## 🤝 Contributing

Issues and Pull Requests are welcome!

- Commits: Follow [Angular Commit Convention](https://github.com/angular/angular/blob/main/CONTRIBUTING.md)
- Style: PEP 8

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ for developers who value deep work**

[⬆ Back to Top](#-devflow-cli)

</div>
