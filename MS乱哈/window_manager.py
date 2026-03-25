import win32gui
import win32process
import psutil

class WindowManager:
    def __init__(self):
        self.hwnd = None
        self.pid = None
        
    def get_window_list(self):
        """获取所有可见窗口列表，优先展示WingsMS窗口，无需手动修改"""
        windows = []
        def callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if title:
                    windows.append((hwnd, title))
            return True
        win32gui.EnumWindows(callback, windows)
        # WingsMS专属：把私服窗口排在最前面
        windows.sort(key=lambda x: 0 if "WingsMS" in x[1] else 1)
        return windows
    
    def bind_window(self, window_title_keyword="WingsMS"):
        """一键绑定WingsMS游戏窗口，兼容冒险岛关键词"""
        windows = self.get_window_list()
        for hwnd, title in windows:
            if window_title_keyword in title or "冒险岛" in title:
                self.hwnd = hwnd
                _, self.pid = win32process.GetWindowThreadProcessId(hwnd)
                return True
        return False
    
    def get_window_rect(self):
        """自动获取游戏窗口的位置和大小，无需手动修改"""
        if self.hwnd:
            rect = win32gui.GetWindowRect(self.hwnd)
            return {
                'left': rect[0],
                'top': rect[1],
                'right': rect[2],
                'bottom': rect[3],
                'width': rect[2] - rect[0],
                'height': rect[3] - rect[1]
            }
        return None
    
    def is_window_exist(self):
        """检查游戏窗口是否存活，关闭后会自动提醒"""
        if self.hwnd:
            return win32gui.IsWindow(self.hwnd)
        return False