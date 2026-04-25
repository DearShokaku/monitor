import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt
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
        self.first_gpu_added = False  # 标记是否已添加第一个GPU到图例
        
        # 修改Y轴标签
        self.plot_widget.setLabel("left", "使用率 (%)", color=CyberpunkTheme.COLOR_TEXT)
    
    def _create_gpu_curve(self, name: str, color: str = None, width: int = 1, show_in_legend: bool = False) -> pg.PlotDataItem:
        """
        创建GPU曲线
        
        Args:
            name: 曲线名称
            color: 曲线颜色
            width: 线宽
            show_in_legend: 是否显示在图例中
            
        Returns:
            曲线对象
        """
        if color is None:
            color = CyberpunkTheme.COLOR_PRIMARY
        
        if show_in_legend:
            # 显示在图例中
            curve = self.plot_widget.plot(
                name=name,
                pen=pg.mkPen(color=color, width=width, style=Qt.SolidLine),
                shadowPen=pg.mkPen(color=color, width=width * 2, alpha=50),
                fillLevel=-0.3,
                brush=pg.mkBrush(color=color, alpha=30)
            )
        else:
            # 不显示在图例中
            curve = self.plot_widget.plot(
                pen=pg.mkPen(color=color, width=width, style=Qt.SolidLine),
                shadowPen=pg.mkPen(color=color, width=width * 2, alpha=30),
                fillLevel=-0.3,
                brush=pg.mkBrush(color=color, alpha=15)
            )
        
        return curve
    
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
            
            # 初始化GPU数据
            if gpu_id not in self.gpu_data:
                self.gpu_data[gpu_id] = np.zeros(self.max_data_points)
                # 使用不同的颜色
                color = CyberpunkTheme.get_chart_colors(gpu_id + 1)[-1]
                # 只有第一个GPU显示在图例中，避免图例过多
                show_legend = not self.first_gpu_added
                if show_legend:
                    self.first_gpu_added = True
                self.gpu_curves[gpu_id] = self._create_gpu_curve(
                    f"{gpu_name} - 使用率", 
                    color, 
                    width=2 if show_legend else 1,
                    show_in_legend=show_legend
                )
            
            # 初始化VRAM数据
            if gpu_id not in self.vram_data:
                self.vram_data[gpu_id] = np.zeros(self.max_data_points)
                # 使用稍暗的颜色表示VRAM
                color = CyberpunkTheme.get_chart_colors(gpu_id + 5)[-1]
                # VRAM曲线不显示在图例中，避免图例过多
                self.vram_curves[gpu_id] = self._create_gpu_curve(
                    f"{gpu_name} - VRAM", 
                    color, 
                    width=1,
                    show_in_legend=False
                )
            
            # 更新GPU使用率数据
            self.gpu_data[gpu_id] = np.roll(self.gpu_data[gpu_id], -1)
            self.gpu_data[gpu_id][-1] = gpu_load
            
            # 更新VRAM使用率数据
            self.vram_data[gpu_id] = np.roll(self.vram_data[gpu_id], -1)
            self.vram_data[gpu_id][-1] = vram_percent
            
            # 更新曲线
            self.gpu_curves[gpu_id].setData(self._get_x_axis(), self.gpu_data[gpu_id])
            self.vram_curves[gpu_id].setData(self._get_x_axis(), self.vram_data[gpu_id])
