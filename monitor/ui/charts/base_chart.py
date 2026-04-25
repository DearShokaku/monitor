import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget, QVBoxLayout
from PyQt5.QtGui import QFont, QFontDatabase
from PyQt5.QtCore import Qt, QPointF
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
        self._y_min = 0
        self._y_max = 100
        self._x_min = 0
        self._x_max = 60
        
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
        
        # 设置标题 - 增大字体
        title_font = QFont("Consolas", 16, QFont.Bold)
        self.plot_widget.setTitle(
            self.title,
            color=CyberpunkTheme.COLOR_PRIMARY,
            size="16pt",
            bold=True
        )
        
        # 设置坐标轴样式
        axis_color = CyberpunkTheme.COLOR_TEXT_DIM
        label_color = CyberpunkTheme.COLOR_TEXT
        
        # 创建更大的字体用于轴标签
        axis_font = QFont("Consolas", 12)
        label_font = QFont("Consolas", 14)
        
        # 底部X轴（时间）
        self.plot_widget.setLabel("bottom", "时间 (秒前)", color=label_color, **{'size': '12pt'})
        self.plot_widget.getAxis("bottom").setPen(axis_color)
        self.plot_widget.getAxis("bottom").setTextPen(label_color)
        self.plot_widget.getAxis("bottom").setTickFont(axis_font)
        
        # 左侧Y轴
        self.plot_widget.setLabel("left", "使用率 (%)", color=label_color, **{'size': '12pt'})
        self.plot_widget.getAxis("left").setPen(axis_color)
        self.plot_widget.getAxis("left").setTextPen(label_color)
        self.plot_widget.getAxis("left").setTickFont(axis_font)
        
        # 设置Y轴范围
        self.plot_widget.setYRange(self._y_min, self._y_max)
        self.plot_widget.setXRange(self._x_min, self._x_max)
        
        # 限制缩放范围 - 防止出现负值和过度缩放
        self.plot_widget.setLimits(
            xMin=self._x_min,
            xMax=self._x_max,
            yMin=self._y_min,
            yMax=self._y_max,
            minXRange=10,  # 最小X轴显示范围
            maxXRange=self._x_max,  # 最大X轴显示范围
            minYRange=10,  # 最小Y轴显示范围
            maxYRange=self._y_max  # 最大Y轴显示范围
        )
        
        # 禁用鼠标滚轮缩放（如果需要可以启用但限制范围）
        # 或者使用自定义的缩放行为
        self.plot_widget.setMouseEnabled(x=False, y=False)  # 禁用鼠标平移
        self.plot_widget.enableAutoRange(axis=pg.ViewBox.XYAxes, enable=False)  # 禁用自动范围
        
        # 显示网格
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)
        
        # 添加图例 - 增大图例字体
        legend = self.plot_widget.addLegend(offset=(-10, 10))
        if legend:
            legend.setLabelTextColor(CyberpunkTheme.COLOR_TEXT)
            # 设置图例字体大小
            for item in legend.items:
                if hasattr(item[1], 'setText'):
                    pass  # 图例字体需要在添加后设置
        
        # 启用抗锯齿
        self.plot_widget.setAntialiasing(True)
    
    def set_axis_limits(self, y_min: float = 0, y_max: float = 100, 
                        x_min: float = None, x_max: float = None):
        """
        设置坐标轴范围并更新限制
        
        Args:
            y_min: Y轴最小值
            y_max: Y轴最大值
            x_min: X轴最小值（默认使用当前值）
            x_max: X轴最大值（默认使用当前值）
        """
        self._y_min = y_min
        self._y_max = y_max
        if x_min is not None:
            self._x_min = x_min
        if x_max is not None:
            self._x_max = x_max
        
        # 更新显示范围
        self.plot_widget.setYRange(self._y_min, self._y_max)
        self.plot_widget.setXRange(self._x_min, self._x_max)
        
        # 更新限制
        self.plot_widget.setLimits(
            xMin=self._x_min,
            xMax=self._x_max,
            yMin=self._y_min,
            yMax=self._y_max,
            minXRange=10,
            maxXRange=self._x_max,
            minYRange=10,
            maxYRange=self._y_max
        )
    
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
