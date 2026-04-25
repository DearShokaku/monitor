import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget
from monitor.ui.charts.base_chart import BaseChart
from monitor.ui.theme import CyberpunkTheme


class MemoryChart(BaseChart):
    """内存使用图表"""
    
    def __init__(self, parent: QWidget = None):
        """
        初始化内存图表
        
        Args:
            parent: 父组件
        """
        super().__init__("内存使用率", parent)
        
        # 初始化数据存储
        self.percent_data = np.zeros(self.max_data_points)
        
        # 创建曲线
        self.percent_curve = self._create_curve("内存", CyberpunkTheme.COLOR_SECONDARY, width=3)
        
        # 修改Y轴标签
        self.plot_widget.setLabel("left", "使用率 (%)", color=CyberpunkTheme.COLOR_TEXT)
    
    def update_data(self, data: dict):
        """
        更新内存数据
        
        Args:
            data: 内存数据字典，包含:
                - percent: 内存使用率百分比
                - total: 总内存
                - used: 已使用内存
                - free: 可用内存
        """
        percent = data.get("percent", 0)
        
        # 更新数据
        self.percent_data = np.roll(self.percent_data, -1)
        self.percent_data[-1] = percent
        
        # 更新曲线
        self.percent_curve.setData(self._get_x_axis(), self.percent_data)
        
        # 动态设置颜色（根据使用率）
        color = CyberpunkTheme.get_usage_color(percent)
        self.percent_curve.setPen(pg.mkPen(color=color, width=3))
        self.percent_curve.setShadowPen(pg.mkPen(color=color, width=6, alpha=50))
