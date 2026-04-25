import psutil
import GPUtil
import time
from typing import Dict, List, Optional, Tuple


class SystemMonitor:
    """系统资源数据采集器"""
    
    def __init__(self):
        """初始化系统监视器"""
        self._prev_network_counters = None
        self._prev_time = None
        self._cpu_count = psutil.cpu_count(logical=True)
        self._cpu_physical_count = psutil.cpu_count(logical=False)
    
    def get_cpu_usage(self) -> Dict[str, any]:
        """
        获取CPU使用情况
        
        Returns:
            包含CPU使用率信息的字典:
            - total: 整体CPU使用率百分比
            - per_core: 每个核心的使用率百分比列表
            - count: 逻辑核心数
            - physical_count: 物理核心数
        """
        total_usage = psutil.cpu_percent(interval=0)
        per_core_usage = psutil.cpu_percent(interval=0, percpu=True)
        
        return {
            "total": total_usage,
            "per_core": per_core_usage,
            "count": self._cpu_count,
            "physical_count": self._cpu_physical_count
        }
    
    def get_memory_usage(self) -> Dict[str, any]:
        """
        获取内存使用情况
        
        Returns:
            包含内存使用信息的字典:
            - total: 总内存大小(GB)
            - used: 已使用内存大小(GB)
            - free: 可用内存大小(GB)
            - percent: 内存使用率百分比
        """
        memory = psutil.virtual_memory()
        
        return {
            "total": round(memory.total / (1024**3), 2),
            "used": round(memory.used / (1024**3), 2),
            "free": round(memory.available / (1024**3), 2),
            "percent": memory.percent
        }
    
    def get_network_speed(self) -> Dict[str, any]:
        """
        获取网络上下行速率
        
        Returns:
            包含网络速率信息的字典:
            - upload_speed: 上传速率(MB/s)
            - download_speed: 下载速率(MB/s)
            - total_upload: 总上传量(GB)
            - total_download: 总下载量(GB)
        """
        current_counters = psutil.net_io_counters()
        current_time = time.time()
        
        if self._prev_network_counters is None or self._prev_time is None:
            self._prev_network_counters = current_counters
            self._prev_time = current_time
            return {
                "upload_speed": 0.0,
                "download_speed": 0.0,
                "total_upload": round(current_counters.bytes_sent / (1024**3), 2),
                "total_download": round(current_counters.bytes_recv / (1024**3), 2)
            }
        
        time_diff = current_time - self._prev_time
        if time_diff <= 0:
            time_diff = 1.0
        
        upload_diff = current_counters.bytes_sent - self._prev_network_counters.bytes_sent
        download_diff = current_counters.bytes_recv - self._prev_network_counters.bytes_recv
        
        upload_speed = (upload_diff / time_diff) / (1024 * 1024)
        download_speed = (download_diff / time_diff) / (1024 * 1024)
        
        self._prev_network_counters = current_counters
        self._prev_time = current_time
        
        return {
            "upload_speed": round(upload_speed, 2),
            "download_speed": round(download_speed, 2),
            "total_upload": round(current_counters.bytes_sent / (1024**3), 2),
            "total_download": round(current_counters.bytes_recv / (1024**3), 2)
        }
    
    def get_gpu_info(self) -> List[Dict[str, any]]:
        """
        获取GPU信息
        
        Returns:
            包含每个GPU信息的字典列表:
            - id: GPU编号
            - name: GPU名称
            - load: GPU使用率百分比
            - memory_total: 显存总量(GB)
            - memory_used: 已使用显存(GB)
            - memory_free: 可用显存(GB)
            - memory_percent: 显存使用率百分比
            - temperature: GPU温度(摄氏度)
        """
        try:
            gpus = GPUtil.getGPUs()
            gpu_info_list = []
            
            for gpu in gpus:
                gpu_info = {
                    "id": gpu.id,
                    "name": gpu.name,
                    "load": round(gpu.load * 100, 1),
                    "memory_total": round(gpu.memoryTotal / 1024, 2),
                    "memory_used": round(gpu.memoryUsed / 1024, 2),
                    "memory_free": round(gpu.memoryFree / 1024, 2),
                    "memory_percent": round((gpu.memoryUsed / gpu.memoryTotal) * 100, 1),
                    "temperature": gpu.temperature
                }
                gpu_info_list.append(gpu_info)
            
            return gpu_info_list
        except Exception:
            return []
    
    def get_all_stats(self) -> Dict[str, any]:
        """
        获取所有系统资源统计信息
        
        Returns:
            包含所有系统资源信息的字典
        """
        return {
            "cpu": self.get_cpu_usage(),
            "memory": self.get_memory_usage(),
            "network": self.get_network_speed(),
            "gpus": self.get_gpu_info(),
            "timestamp": time.time()
        }
