import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGroupBox, QLabel, QProgressBar, QSplitter, QFrame
)
from PyQt5.QtCore import QTimer, Qt, pyqtSignal, QObject
from PyQt5.QtGui import QFont

from monitor.data_collector import SystemMonitor
from monitor.ui.theme import CyberpunkTheme
from monitor.ui.charts import CPUChart, MemoryChart, NetworkChart, GPUChart


class DataUpdateSignal(QObject):
    """数据更新信号类，用于线程安全的UI更新"""
    update_signal = pyqtSignal(dict)


class MainWindow(QMainWindow):
    """主窗口 - 赛博朋克系统监视器"""
    
    def __init__(self):
        """初始化主窗口"""
        super().__init__()
        
        # 初始化系统监视器
        self.system_monitor = SystemMonitor()
        
        # 初始化数据更新信号
        self.data_signal = DataUpdateSignal()
        self.data_signal.update_signal.connect(self.on_data_updated)
        
        # 设置窗口属性
        self.setWindowTitle("赛博朋克系统监视器")
        self.setMinimumSize(1200, 800)
        self.resize(1400, 900)
        
        # 应用主题
        self.setStyleSheet(CyberpunkTheme.get_stylesheet())
        
        # 创建UI
        self._create_ui()
        
        # 启动数据更新定时器
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self._update_data)
        self.update_timer.start(1000)  # 每秒更新一次
        
        # 状态栏
        self.statusBar().showMessage("系统监视器运行中...")
    
    def _create_ui(self):
        """创建UI界面"""
        # 中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # 标题栏
        title_label = QLabel("赛博朋克系统监视器")
        title_label.setStyleSheet(f"""
            font-size: {CyberpunkTheme.FONT_SIZE_TITLE};
            font-weight: bold;
            color: {CyberpunkTheme.COLOR_PRIMARY};
            padding: 15px;
        """)
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # 分割线
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"color: {CyberpunkTheme.COLOR_PRIMARY};")
        main_layout.addWidget(line)
        
        # 数据面板（顶部）
        data_panel = self._create_data_panel()
        main_layout.addWidget(data_panel)
        
        # 图表区域（底部）
        charts_splitter = QSplitter(Qt.Horizontal)
        
        # 左侧图表（CPU和内存）
        left_charts = QSplitter(Qt.Vertical)
        self.cpu_chart = CPUChart()
        self.memory_chart = MemoryChart()
        left_charts.addWidget(self.cpu_chart)
        left_charts.addWidget(self.memory_chart)
        
        # 右侧图表（网络和GPU）
        right_charts = QSplitter(Qt.Vertical)
        self.network_chart = NetworkChart()
        self.gpu_chart = GPUChart()
        right_charts.addWidget(self.network_chart)
        right_charts.addWidget(self.gpu_chart)
        
        charts_splitter.addWidget(left_charts)
        charts_splitter.addWidget(right_charts)
        charts_splitter.setSizes([700, 700])
        
        main_layout.addWidget(charts_splitter, stretch=1)
    
    def _create_data_panel(self) -> QWidget:
        """
        创建数据面板（显示实时数值）
        
        Returns:
            数据面板部件
        """
        panel = QWidget()
        layout = QHBoxLayout(panel)
        layout.setSpacing(15)
        
        # CPU信息组
        cpu_group = QGroupBox("CPU")
        cpu_layout = QVBoxLayout(cpu_group)
        cpu_layout.setSpacing(8)
        
        self.cpu_total_label = QLabel("整体使用率: 0%")
        self.cpu_total_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_LARGE}; font-weight: bold; color: {CyberpunkTheme.COLOR_PRIMARY};")
        
        self.cpu_cores_label = QLabel("核心数: 0")
        self.cpu_cores_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_TEXT_DIM};")
        
        self.cpu_progress = QProgressBar()
        self.cpu_progress.setRange(0, 100)
        self.cpu_progress.setValue(0)
        # 移除固定高度，使用最小高度让它可以自适应缩放
        self.cpu_progress.setMinimumHeight(25)
        self.cpu_progress.setSizePolicy(self.cpu_progress.sizePolicy().horizontalPolicy(), 
                                         self.cpu_progress.sizePolicy().Policy.Expanding)
        
        cpu_layout.addWidget(self.cpu_total_label)
        cpu_layout.addWidget(self.cpu_cores_label)
        cpu_layout.addWidget(self.cpu_progress, stretch=1)
        
        # 内存信息组
        memory_group = QGroupBox("内存")
        memory_layout = QVBoxLayout(memory_group)
        memory_layout.setSpacing(8)
        
        self.memory_usage_label = QLabel("使用率: 0%")
        self.memory_usage_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_LARGE}; font-weight: bold; color: {CyberpunkTheme.COLOR_SECONDARY};")
        
        self.memory_detail_label = QLabel("0GB / 0GB")
        self.memory_detail_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_TEXT_DIM};")
        
        self.memory_progress = QProgressBar()
        self.memory_progress.setRange(0, 100)
        self.memory_progress.setValue(0)
        # 移除固定高度，使用最小高度让它可以自适应缩放
        self.memory_progress.setMinimumHeight(25)
        self.memory_progress.setSizePolicy(self.memory_progress.sizePolicy().horizontalPolicy(), 
                                           self.memory_progress.sizePolicy().Policy.Expanding)
        
        memory_layout.addWidget(self.memory_usage_label)
        memory_layout.addWidget(self.memory_detail_label)
        memory_layout.addWidget(self.memory_progress, stretch=1)
        
        # 网络信息组
        network_group = QGroupBox("网络")
        network_layout = QVBoxLayout(network_group)
        network_layout.setSpacing(8)
        
        self.network_upload_label = QLabel("上传: 0.00 MB/s")
        self.network_upload_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_ACCENT};")
        
        self.network_download_label = QLabel("下载: 0.00 MB/s")
        self.network_download_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_PRIMARY};")
        
        self.network_total_label = QLabel("总计: ↑0.00GB / ↓0.00GB")
        self.network_total_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_SMALL}; color: {CyberpunkTheme.COLOR_TEXT_DIM};")
        
        network_layout.addWidget(self.network_upload_label)
        network_layout.addWidget(self.network_download_label)
        network_layout.addWidget(self.network_total_label)
        
        # GPU信息组
        gpu_group = QGroupBox("GPU")
        gpu_layout = QVBoxLayout(gpu_group)
        gpu_layout.setSpacing(8)
        
        self.gpu_name_label = QLabel("检测中...")
        self.gpu_name_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; font-weight: bold; color: {CyberpunkTheme.COLOR_TEXT};")
        
        self.gpu_load_label = QLabel("使用率: 0%")
        self.gpu_load_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_SECONDARY};")
        
        self.gpu_vram_label = QLabel("VRAM: 0GB / 0GB (0%)")
        self.gpu_vram_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_SMALL}; color: {CyberpunkTheme.COLOR_TEXT_DIM};")
        
        self.gpu_temp_label = QLabel("温度: 0°C")
        self.gpu_temp_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_WARNING};")
        
        gpu_layout.addWidget(self.gpu_name_label)
        gpu_layout.addWidget(self.gpu_load_label)
        gpu_layout.addWidget(self.gpu_vram_label)
        gpu_layout.addWidget(self.gpu_temp_label)
        
        # 添加到布局
        layout.addWidget(cpu_group)
        layout.addWidget(memory_group)
        layout.addWidget(network_group)
        layout.addWidget(gpu_group)
        
        # 保存引用以便后续更新
        self.cpu_group = cpu_group
        self.memory_group = memory_group
        self.network_group = network_group
        self.gpu_group = gpu_group
        
        return panel
    
    def _update_data(self):
        """定时器触发的数据更新"""
        # 获取数据并通过信号发送（确保线程安全）
        data = self.system_monitor.get_all_stats()
        self.data_signal.update_signal.emit(data)
    
    def on_data_updated(self, data: dict):
        """
        数据更新回调
        
        Args:
            data: 系统资源数据
        """
        # 更新CPU数据
        cpu_data = data.get("cpu", {})
        self._update_cpu_data(cpu_data)
        
        # 更新内存数据
        memory_data = data.get("memory", {})
        self._update_memory_data(memory_data)
        
        # 更新网络数据
        network_data = data.get("network", {})
        self._update_network_data(network_data)
        
        # 更新GPU数据
        gpu_data = data.get("gpus", [])
        self._update_gpu_data(gpu_data)
        
        # 更新图表
        self.cpu_chart.update_data(cpu_data)
        self.memory_chart.update_data(memory_data)
        self.network_chart.update_data(network_data)
        self.gpu_chart.update_data(gpu_data)
    
    def _update_cpu_data(self, data: dict):
        """更新CPU显示数据"""
        total = data.get("total", 0)
        count = data.get("count", 0)
        physical_count = data.get("physical_count", 0)
        
        self.cpu_total_label.setText(f"整体使用率: {total}%")
        self.cpu_cores_label.setText(f"核心数: {physical_count} 物理 / {count} 逻辑")
        self.cpu_progress.setValue(int(total))
        
        # 根据使用率设置进度条颜色
        color = CyberpunkTheme.get_usage_color(total)
        if color == CyberpunkTheme.COLOR_DANGER:
            self.cpu_progress.setProperty("danger", True)
            self.cpu_progress.setProperty("warning", False)
        elif color == CyberpunkTheme.COLOR_WARNING:
            self.cpu_progress.setProperty("warning", True)
            self.cpu_progress.setProperty("danger", False)
        else:
            self.cpu_progress.setProperty("warning", False)
            self.cpu_progress.setProperty("danger", False)
        self.cpu_progress.style().unpolish(self.cpu_progress)
        self.cpu_progress.style().polish(self.cpu_progress)
    
    def _update_memory_data(self, data: dict):
        """更新内存显示数据"""
        percent = data.get("percent", 0)
        total = data.get("total", 0)
        used = data.get("used", 0)
        free = data.get("free", 0)
        
        self.memory_usage_label.setText(f"使用率: {percent}%")
        self.memory_detail_label.setText(f"{used}GB / {total}GB (空闲: {free}GB)")
        self.memory_progress.setValue(int(percent))
        
        # 根据使用率设置进度条颜色
        color = CyberpunkTheme.get_usage_color(percent)
        if color == CyberpunkTheme.COLOR_DANGER:
            self.memory_progress.setProperty("danger", True)
            self.memory_progress.setProperty("warning", False)
        elif color == CyberpunkTheme.COLOR_WARNING:
            self.memory_progress.setProperty("warning", True)
            self.memory_progress.setProperty("danger", False)
        else:
            self.memory_progress.setProperty("warning", False)
            self.memory_progress.setProperty("danger", False)
        self.memory_progress.style().unpolish(self.memory_progress)
        self.memory_progress.style().polish(self.memory_progress)
    
    def _update_network_data(self, data: dict):
        """更新网络显示数据"""
        upload_speed = data.get("upload_speed", 0)
        download_speed = data.get("download_speed", 0)
        total_upload = data.get("total_upload", 0)
        total_download = data.get("total_download", 0)
        
        self.network_upload_label.setText(f"上传: {upload_speed:.2f} MB/s")
        self.network_download_label.setText(f"下载: {download_speed:.2f} MB/s")
        self.network_total_label.setText(f"总计: ↑{total_upload:.2f}GB / ↓{total_download:.2f}GB")
    
    def _update_gpu_data(self, data: list):
        """更新GPU显示数据"""
        if not data:
            self.gpu_name_label.setText("未检测到GPU")
            self.gpu_load_label.setText("使用率: N/A")
            self.gpu_vram_label.setText("VRAM: N/A")
            self.gpu_temp_label.setText("温度: N/A")
            return
        
        # 显示第一个GPU的数据
        gpu = data[0]
        name = gpu.get("name", "GPU")
        load = gpu.get("load", 0)
        memory_used = gpu.get("memory_used", 0)
        memory_total = gpu.get("memory_total", 0)
        memory_percent = gpu.get("memory_percent", 0)
        temperature = gpu.get("temperature", 0)
        
        self.gpu_name_label.setText(f"{name}")
        self.gpu_load_label.setText(f"使用率: {load}%")
        self.gpu_vram_label.setText(f"VRAM: {memory_used}GB / {memory_total}GB ({memory_percent}%)")
        self.gpu_temp_label.setText(f"温度: {temperature}°C")
        
        # 根据温度设置颜色
        if temperature >= 85:
            self.gpu_temp_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_DANGER}; font-weight: bold;")
        elif temperature >= 75:
            self.gpu_temp_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_WARNING};")
        else:
            self.gpu_temp_label.setStyleSheet(f"font-size: {CyberpunkTheme.FONT_SIZE_NORMAL}; color: {CyberpunkTheme.COLOR_TEXT_DIM};")
    
    def closeEvent(self, event):
        """窗口关闭事件"""
        # 停止定时器
        if hasattr(self, 'update_timer') and self.update_timer.isActive():
            self.update_timer.stop()
        
        event.accept()
