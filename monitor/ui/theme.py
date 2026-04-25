class CyberpunkTheme:
    """赛博朋克风格主题配置类"""
    
    # 主色调 - 赛博朋克风格的荧光绿和蓝色
    COLOR_PRIMARY = "#00ff41"  # 荧光绿 - 主色调
    COLOR_SECONDARY = "#00d4ff"  # 荧光蓝 - 辅助色
    COLOR_ACCENT = "#ff00ff"  # 洋红色 - 强调色
    COLOR_WARNING = "#ffcc00"  # 黄色 - 警告
    COLOR_DANGER = "#ff3333"  # 红色 - 危险/高负载
    
    # 背景色
    COLOR_BACKGROUND_DARK = "#0a0e17"  # 深色背景
    COLOR_BACKGROUND = "#0f1419"  # 主背景
    COLOR_BACKGROUND_LIGHT = "#141920"  # 稍亮的背景
    
    # 边框和分割线
    COLOR_BORDER = "#1a2332"  # 边框色
    COLOR_BORDER_LIGHT = "#2a3545"  # 亮边框
    
    # 文字颜色
    COLOR_TEXT = "#e0e6ed"  # 主文本色
    COLOR_TEXT_DIM = "#7a8490"  # 暗淡文本
    COLOR_TEXT_BRIGHT = "#ffffff"  # 高亮文本
    
    # 图表颜色
    CHART_COLORS = [
        COLOR_PRIMARY,
        COLOR_SECONDARY,
        COLOR_ACCENT,
        "#00ff88",
        "#00ccff",
        "#ff66ff",
        "#88ff00",
        "#ff0088"
    ]
    
    # 字体大小配置
    FONT_SIZE_SMALL = "12px"
    FONT_SIZE_NORMAL = "14px"
    FONT_SIZE_LARGE = "16px"
    FONT_SIZE_XLARGE = "18px"
    FONT_SIZE_TITLE = "28px"
    
    @staticmethod
    def get_stylesheet() -> str:
        """
        获取完整的Qt样式表
        
        Returns:
            赛博朋克风格的Qt样式表字符串
        """
        return f"""
        /* 全局样式 - 增大字体并确保DPI独立性 */
        QMainWindow, QWidget {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND};
            color: {CyberpunkTheme.COLOR_TEXT};
            font-family: "Consolas", "Monaco", "Microsoft YaHei", monospace;
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
        }}
        
        /* 分组框样式 - 赛博朋克风格 */
        QGroupBox {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_LIGHT};
            border: 3px solid {CyberpunkTheme.COLOR_PRIMARY};
            border-radius: 8px;
            margin-top: 20px;
            padding-top: 15px;
            padding-left: 10px;
            padding-right: 10px;
            padding-bottom: 10px;
            font-weight: bold;
            font-size: {CyberpunkTheme.FONT_SIZE_LARGE};
            color: {CyberpunkTheme.COLOR_PRIMARY};
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 15px;
            padding: 0 10px;
            background-color: {CyberpunkTheme.COLOR_BACKGROUND};
        }}
        
        /* 标签样式 */
        QLabel {{
            color: {CyberpunkTheme.COLOR_TEXT};
            background-color: transparent;
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
        }}
        
        QLabel[bright="true"] {{
            color: {CyberpunkTheme.COLOR_PRIMARY};
            font-weight: bold;
            font-size: {CyberpunkTheme.FONT_SIZE_LARGE};
        }}
        
        QLabel[dim="true"] {{
            color: {CyberpunkTheme.COLOR_TEXT_DIM};
            font-size: {CyberpunkTheme.FONT_SIZE_SMALL};
        }}
        
        /* 进度条样式 - 增大高度并移除固定尺寸 */
        QProgressBar {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            border: 2px solid {CyberpunkTheme.COLOR_BORDER};
            border-radius: 5px;
            text-align: center;
            color: {CyberpunkTheme.COLOR_TEXT};
            font-weight: bold;
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
            min-height: 20px;
            max-height: 40px;
        }}
        
        QProgressBar::chunk {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            border-radius: 3px;
        }}
        
        QProgressBar[warning="true"]::chunk {{
            background-color: {CyberpunkTheme.COLOR_WARNING};
        }}
        
        QProgressBar[danger="true"]::chunk {{
            background-color: {CyberpunkTheme.COLOR_DANGER};
        }}
        
        /* 按钮样式 */
        QPushButton {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_LIGHT};
            border: 2px solid {CyberpunkTheme.COLOR_PRIMARY};
            border-radius: 5px;
            padding: 10px 20px;
            color: {CyberpunkTheme.COLOR_PRIMARY};
            font-weight: bold;
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
        }}
        
        QPushButton:hover {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            color: {CyberpunkTheme.COLOR_BACKGROUND};
        }}
        
        QPushButton:pressed {{
            background-color: {CyberpunkTheme.COLOR_SECONDARY};
            border-color: {CyberpunkTheme.COLOR_SECONDARY};
        }}
        
        /* 滚动条样式 */
        QScrollBar:vertical {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            width: 16px;
            border-radius: 8px;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            border-radius: 8px;
            min-height: 40px;
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            height: 16px;
            border-radius: 8px;
        }}
        
        QScrollBar::handle:horizontal {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            border-radius: 8px;
            min-width: 40px;
        }}
        
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
            width: 0px;
        }}
        
        /* 菜单样式 */
        QMenuBar {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            border-bottom: 2px solid {CyberpunkTheme.COLOR_PRIMARY};
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
        }}
        
        QMenuBar::item {{
            background-color: transparent;
            padding: 8px 16px;
            color: {CyberpunkTheme.COLOR_TEXT};
        }}
        
        QMenuBar::item:selected {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            color: {CyberpunkTheme.COLOR_BACKGROUND};
        }}
        
        QMenu {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND};
            border: 2px solid {CyberpunkTheme.COLOR_PRIMARY};
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
        }}
        
        QMenu::item {{
            padding: 8px 35px;
            color: {CyberpunkTheme.COLOR_TEXT};
        }}
        
        QMenu::item:selected {{
            background-color: {CyberpunkTheme.COLOR_PRIMARY};
            color: {CyberpunkTheme.COLOR_BACKGROUND};
        }}
        
        /* 状态栏样式 */
        QStatusBar {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            border-top: 2px solid {CyberpunkTheme.COLOR_PRIMARY};
            color: {CyberpunkTheme.COLOR_PRIMARY};
            font-size: {CyberpunkTheme.FONT_SIZE_NORMAL};
            min-height: 30px;
        }}
        
        /* 工具栏样式 */
        QToolBar {{
            background-color: {CyberpunkTheme.COLOR_BACKGROUND_DARK};
            border-bottom: 2px solid {CyberpunkTheme.COLOR_PRIMARY};
            spacing: 8px;
            min-height: 40px;
        }}
        
        /* 分割线样式 */
        QFrame[frameShape="4"], QFrame[frameShape="5"] {{
            color: {CyberpunkTheme.COLOR_PRIMARY};
            border-width: 2px;
        }}
        """
    
    @staticmethod
    def get_chart_colors(count: int = None) -> list:
        """
        获取图表颜色列表
        
        Args:
            count: 需要的颜色数量，如果为None则返回所有颜色
            
        Returns:
            颜色列表
        """
        if count is None:
            return CyberpunkTheme.CHART_COLORS
        
        colors = []
        for i in range(count):
            colors.append(CyberpunkTheme.CHART_COLORS[i % len(CyberpunkTheme.CHART_COLORS)])
        return colors
    
    @staticmethod
    def get_usage_color(percent: float) -> str:
        """
        根据使用率获取对应的颜色
        
        Args:
            percent: 使用率百分比(0-100)
            
        Returns:
            对应的颜色值
        """
        if percent >= 90:
            return CyberpunkTheme.COLOR_DANGER
        elif percent >= 70:
            return CyberpunkTheme.COLOR_WARNING
        else:
            return CyberpunkTheme.COLOR_PRIMARY
