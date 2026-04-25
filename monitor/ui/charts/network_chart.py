import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QFont
from monitor.ui.charts.base_chart import BaseChart
from monitor.ui.theme import CyberpunkTheme


class NetworkChart(BaseChart):
    """网络速率图表"""
    
    def __init__(self, parent: QWidget = None):
        """
        初始化网络图表
        
        Args:
            parent: 父组件
        """
        super().__init__("网络速率", parent)
        
        # 初始化数据存储
        self.upload_data = np.zeros(self.max_data_points)
        self.download_data = np.zeros(self.max_data_points)
        
        # 创建曲线
        self.upload_curve = self._create_curve("上传", CyberpunkTheme.COLOR_ACCENT, width=2)
        self.download_curve = self._create_curve("下载", CyberpunkTheme.COLOR_PRIMARY, width=2)
        
        # 修改Y轴标签和范围
        axis_font = QFont("Consolas", 12)
        self.plot_widget.setLabel("left", "速率 (MB/s)", color=CyberpunkTheme.COLOR_TEXT, **{'size': '12pt'})
        self.plot_widget.getAxis("left").setTickFont(axis_font)
        
        # 设置初始范围，使用set_axis_limits确保限制也被设置
        self.set_axis_limits(y_min=0, y_max=10)  # 默认0-10 MB/s，会动态调整
    
    def update_data(self, data: dict):
        """
        更新网络数据
        
        Args:
            data: 网络数据字典，包含:
                - upload_speed: 上传速率 (MB/s)
                - download_speed: 下载速率 (MB/s)
                - total_upload: 总上传量
                - total_download: 总下载量
        """
        upload_speed = data.get("upload_speed", 0)
        download_speed = data.get("download_speed", 0)
        
        # 更新数据
        self.upload_data = np.roll(self.upload_data, -1)
        self.upload_data[-1] = upload_speed
        
        self.download_data = np.roll(self.download_data, -1)
        self.download_data[-1] = download_speed
        
        # 更新曲线
        self.upload_curve.setData(self._get_x_axis(), self.upload_data)
        self.download_curve.setData(self._get_x_axis(), self.download_data)
        
        # 动态调整Y轴范围 - 使用set_axis_limits确保限制也被设置
        max_speed = max(np.max(self.upload_data), np.max(self.download_data))
        if max_speed > 0:
            # 设置合适的上限，稍微比最大值高一些
            y_max = max(10, np.ceil(max_speed * 1.2))
            # 只在范围变化时更新，避免频繁调用
            if y_max != self._y_max:
                self.set_axis_limits(y_min=0, y_max=y_max)
