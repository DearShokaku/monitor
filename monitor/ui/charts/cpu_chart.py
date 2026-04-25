import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from monitor.ui.charts.base_chart import BaseChart
from monitor.ui.theme import CyberpunkTheme


class CPUChart(BaseChart):
    """CPU使用率图表"""
    
    def __init__(self, parent: QWidget = None):
        """
        初始化CPU图表
        
        Args:
            parent: 父组件
        """
        super().__init__("CPU 使用率", parent)
        
        # 初始化数据存储
        self.total_data = np.zeros(self.max_data_points)
        self.core_data = {}  # 存储每个核心的数据
        self.core_curves = {}  # 存储每个核心的曲线
        self._show_core_curves = True  # 是否显示核心曲线
        
        # 创建整体使用率曲线 - 这是唯一显示在图例中的曲线
        self.total_curve = self._create_total_curve()
        
        # 重新设置图例 - 只包含整体使用率
        self._setup_legend()
    
    def _create_total_curve(self) -> pg.PlotDataItem:
        """
        创建整体使用率曲线（显示在图例中）
        
        Returns:
            曲线对象
        """
        color = CyberpunkTheme.COLOR_PRIMARY
        curve = self.plot_widget.plot(
            name="整体",
            pen=pg.mkPen(color=color, width=4, style=Qt.SolidLine),
            shadowPen=pg.mkPen(color=color, width=8, alpha=50),
            fillLevel=-0.3,
            brush=pg.mkBrush(color=color, alpha=40)
        )
        return curve
    
    def _create_core_curve(self, color: str) -> pg.PlotDataItem:
        """
        创建核心使用率曲线（不显示在图例中）
        
        Args:
            color: 曲线颜色
            
        Returns:
            曲线对象
        """
        curve = self.plot_widget.plot(
            pen=pg.mkPen(color=color, width=1, style=Qt.SolidLine),
            shadowPen=pg.mkPen(color=color, width=2, alpha=30),
            fillLevel=None  # 核心曲线不填充，避免图表太乱
        )
        return curve
    
    def _setup_legend(self):
        """设置图例 - 只包含整体使用率"""
        # 清除现有图例
        if self.plot_widget.plotItem.legend:
            self.plot_widget.plotItem.legend.clear()
            self.plot_widget.plotItem.legend = None
        
        # 重新添加图例 - 只显示整体使用率
        legend = self.plot_widget.addLegend(offset=(-10, 10))
        if legend:
            legend.setLabelTextColor(CyberpunkTheme.COLOR_TEXT)
            # 设置图例字体
            legend_label_font = QFont("Consolas", 12)
            # 只将整体曲线添加到图例
            legend.addItem(self.total_curve, "整体")
    
    def update_data(self, data: dict):
        """
        更新CPU数据
        
        Args:
            data: CPU数据字典，包含:
                - total: 整体使用率
                - per_core: 每个核心的使用率列表
        """
        total_usage = data.get("total", 0)
        per_core = data.get("per_core", [])
        
        # 更新整体使用率数据
        self.total_data = np.roll(self.total_data, -1)
        self.total_data[-1] = total_usage
        
        # 更新整体曲线
        self.total_curve.setData(self._get_x_axis(), self.total_data)
        
        # 动态添加/更新核心曲线（不添加到图例）
        for i, core_usage in enumerate(per_core):
            core_id = i  # 使用索引作为ID
            
            # 如果核心不存在，初始化数据和曲线
            if core_id not in self.core_data:
                self.core_data[core_id] = np.zeros(self.max_data_points)
                # 使用不同的颜色（跳过第一个颜色，因为整体使用率已经用了）
                color_index = (i + 1) % len(CyberpunkTheme.CHART_COLORS)
                color = CyberpunkTheme.CHART_COLORS[color_index]
                self.core_curves[core_id] = self._create_core_curve(color)
            
            # 更新核心数据
            self.core_data[core_id] = np.roll(self.core_data[core_id], -1)
            self.core_data[core_id][-1] = core_usage
            
            # 更新曲线
            self.core_curves[core_id].setData(self._get_x_axis(), self.core_data[core_id])
