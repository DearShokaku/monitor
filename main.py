#!/usr/bin/env python3
"""
赛博朋克系统监视器 - 主程序入口
基于Python+PyQt5的赛博朋克风格本地系统资源监视器
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon

from monitor.ui.main_window import MainWindow
from monitor import __version__


def main():
    """主函数"""
    # 创建应用实例
    app = QApplication(sys.argv)
    
    # 设置应用信息
    app.setApplicationName("赛博朋克系统监视器")
    app.setApplicationVersion(__version__)
    app.setOrganizationName("DearShokaku")
    
    # 创建主窗口
    window = MainWindow()
    
    # 显示窗口
    window.show()
    
    # 运行应用主循环
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
