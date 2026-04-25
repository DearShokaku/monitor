import numpy as np
from PyQt5.QtWidgets import QWidget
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
        
        # 创建整体使用率曲线
        self.total_curve = self._create_curve("整体", CyberpunkTheme.COLOR_PRIMARY, width=3)
        
        # 默认显示整体使用率，核心使用率会在运行时动态添加
    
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
        
        # 动态添加核心曲线
        for i, core_usage in enumerate(per_core):
            core_name = f"核心{i+1}"
            
            # 如果核心不存在，初始化数据和曲线
            if core_name not in self.core_data:
                self.core_data[core_name] = np.zeros(self.max_data_points)
                # 使用不同的颜色
                color = CyberpunkTheme.get_chart_colors(i + 1)[-1]
                self.core_curves[core_name] = self._create_curve(core_name, color, width=1)
            
            # 更新核心数据
            self.core_data[core_name] = np.roll(self.core_data[core_name], -1)
            self.core_data[core_name][-1] = core_usage
            
            # 更新曲线
            self.core_curves[core_name].setData(self._get_x_axis(), self.core_data[core_name])
