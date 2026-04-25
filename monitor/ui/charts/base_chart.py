import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget, QVBoxLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import numpy as np
from monitor.ui.theme import CyberpunkTheme


class BaseChart(QWidget):
    """图表组件基类"""
    
    def __init__(self, title: str, parent: QWidget = None):
        """
        初始化图表组件
        
        Args:
            title: 图表标题
            parent: 父组件
        """
        super().__init__(parent)
        self.title = title
        self.max_data_points = 60  # 显示60个数据点（约1分钟，每秒刷新一次）
        
        self._init_ui()
        self._setup_chart()
    
    def _init_ui(self):
        """初始化UI布局"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # 创建图表窗口
        self.plot_widget = pg.PlotWidget()
        layout.addWidget(self.plot_widget)
    
    def _setup_chart(self):
        """设置图表样式"""
        # 设置背景色
        self.plot_widget.setBackground(CyberpunkTheme.COLOR_BACKGROUND_DARK)
        
        # 设置标题
        self.plot_widget.setTitle(
            self.title,
            color=CyberpunkTheme.COLOR_PRIMARY,
            size="20pt",
            bold=True
        )
        
        # 设置坐标轴样式
        axis_color = CyberpunkTheme.COLOR_TEXT_DIM
        label_color = CyberpunkTheme.COLOR_TEXT
        
        # 设置坐标轴标签字体大小
        label_style = {'color': label_color, 'font-size': '18pt'}
        tick_font = QFont("Consolas", 14)
        
        # 底部X轴（时间）
        self.plot_widget.setLabel("bottom", "时间 (秒前)", **label_style)
        self.plot_widget.getAxis("bottom").setPen(axis_color)
        self.plot_widget.getAxis("bottom").setTextPen(label_color)
        self.plot_widget.getAxis("bottom").setTickFont(tick_font)
        
        # 左侧Y轴
        self.plot_widget.setLabel("left", "使用率 (%)", **label_style)
        self.plot_widget.getAxis("left").setPen(axis_color)
        self.plot_widget.getAxis("left").setTextPen(label_color)
        self.plot_widget.getAxis("left").setTickFont(tick_font)
        
        # 设置Y轴范围并锁定
        self.plot_widget.setYRange(0, 100, padding=0)
        self.plot_widget.setLimits(yMin=0, yMax=100)
        
        # 禁用鼠标滚轮缩放，防止缩放导致负值
        self.plot_widget.setMouseEnabled(x=False, y=False)
        
        # 显示网格
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)
        
        # 添加图例，设置更大的字体
        legend = self.plot_widget.addLegend(offset=(-10, 10))
        if legend:
            legend.setLabelTextSize('14pt')
        
        # 启用抗锯齿
        self.plot_widget.setAntialiasing(True)
    
    def update_data(self, data: dict):
        """
        更新图表数据（子类需实现）
        
        Args:
            data: 新的数据点
        """
        raise NotImplementedError("子类必须实现update_data方法")
    
    def _create_curve(self, name: str, color: str = None, width: int = 2) -> pg.PlotDataItem:
        """
        创建曲线
        
        Args:
            name: 曲线名称（用于图例）
            color: 曲线颜色
            width: 线宽
            
        Returns:
            曲线对象
        """
        if color is None:
            color = CyberpunkTheme.COLOR_PRIMARY
        
        # 创建曲线，带有闪烁发光效果
        curve = self.plot_widget.plot(
            name=name,
            pen=pg.mkPen(color=color, width=width, style=Qt.SolidLine),
            shadowPen=pg.mkPen(color=color, width=width * 2, alpha=50),
            fillLevel=-0.3,
            brush=pg.mkBrush(color=color, alpha=30)
        )
        
        return curve
    
    def _get_x_axis(self) -> np.ndarray:
        """
        获取X轴数据（时间轴）
        
        Returns:
            X轴数组
        """
        return np.linspace(self.max_data_points - 1, 0, self.max_data_points)
