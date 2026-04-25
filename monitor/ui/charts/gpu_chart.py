import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget
from monitor.ui.charts.base_chart import BaseChart
from monitor.ui.theme import CyberpunkTheme


class GPUChart(BaseChart):
    """GPU使用率和VRAM图表"""
    
    def __init__(self, parent: QWidget = None):
        """
        初始化GPU图表
        
        Args:
            parent: 父组件
        """
        super().__init__("GPU 状态", parent)
        
        # 初始化数据存储
        self.gpu_data = {}  # 存储每个GPU的使用率数据
        self.vram_data = {}  # 存储每个GPU的VRAM数据
        self.gpu_curves = {}  # 存储每个GPU的使用率曲线
        self.vram_curves = {}  # 存储每个GPU的VRAM曲线
        
        # 修改Y轴标签
        self.plot_widget.setLabel("left", "使用率 (%)", color=CyberpunkTheme.COLOR_TEXT)
    
    def update_data(self, data: list):
        """
        更新GPU数据
        
        Args:
            data: GPU数据列表，每个元素包含:
                - id: GPU编号
                - name: GPU名称
                - load: GPU使用率百分比
                - memory_used: 已使用显存
                - memory_total: 显存总量
                - memory_percent: 显存使用率百分比
        """
        for gpu_info in data:
            gpu_id = gpu_info.get("id", 0)
            gpu_name = gpu_info.get("name", f"GPU{gpu_id}")
            gpu_load = gpu_info.get("load", 0)
            vram_percent = gpu_info.get("memory_percent", 0)
            
            # GPU使用率曲线名称
            gpu_curve_name = f"{gpu_name} - 使用率"
            # VRAM使用率曲线名称
            vram_curve_name = f"{gpu_name} - VRAM"
            
            # 初始化GPU数据
            if gpu_id not in self.gpu_data:
                self.gpu_data[gpu_id] = np.zeros(self.max_data_points)
                # 使用不同的颜色
                color = CyberpunkTheme.get_chart_colors(gpu_id + 1)[-1]
                self.gpu_curves[gpu_id] = self._create_curve(gpu_curve_name, color, width=2)
            
            # 初始化VRAM数据
            if gpu_id not in self.vram_data:
                self.vram_data[gpu_id] = np.zeros(self.max_data_points)
                # 使用稍暗的颜色表示VRAM
                color = CyberpunkTheme.get_chart_colors(gpu_id + 5)[-1]
                self.vram_curves[gpu_id] = self._create_curve(vram_curve_name, color, width=2)
            
            # 更新GPU使用率数据
            self.gpu_data[gpu_id] = np.roll(self.gpu_data[gpu_id], -1)
            self.gpu_data[gpu_id][-1] = gpu_load
            
            # 更新VRAM使用率数据
            self.vram_data[gpu_id] = np.roll(self.vram_data[gpu_id], -1)
            self.vram_data[gpu_id][-1] = vram_percent
            
            # 更新曲线
            self.gpu_curves[gpu_id].setData(self._get_x_axis(), self.gpu_data[gpu_id])
            self.vram_curves[gpu_id].setData(self._get_x_axis(), self.vram_data[gpu_id])
