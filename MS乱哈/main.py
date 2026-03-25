import sys
import threading
from window_manager import WindowManager
from dd_keyboard import DDKeyboard
from vision import VisionSystem
from patrol import PatrolSystem
from buff_system import BuffSystem
import tkinter as tk
from gui_config import ConfigGUI

class MapleStoryBot:
    def __init__(self):
        self.wm = None
        self.keyboard = None
        self.vision = None
        self.patrol = None
        self.buff = None
        self.config = {}
        self.is_running = False
        
    def initialize(self, config, window_manager):
        self.config = config
        self.wm = window_manager
        
        if not self.wm.is_window_exist():
            print("WingsMS游戏窗口不存在！")
            return False
            
        try:
            self.keyboard = DDKeyboard()
        except Exception as e:
            print(f"键盘驱动初始化失败：{e}")
            return False
            
        self.vision = VisionSystem(self.wm)
        if config.get('character_name_template'):
            self.vision.set_character_name_template(
                config['character_name_template']
            )
            
        self.patrol = PatrolSystem(self.vision, self.keyboard, config)
        self.buff = BuffSystem(self.keyboard, config)
        
        return True
        
    def start(self):
        if not self.is_running:
            self.is_running = True
            self.buff.start_buff_timer()
            self.patrol.start_patrol()
            
            patrol_thread = threading.Thread(target=self.patrol.patrol_loop)
            patrol_thread.daemon = True
            patrol_thread.start()
            
            print("脚本运行中...")
            
    def stop(self):
        self.is_running = False
        if self.patrol:
            self.patrol.stop_patrol()
        if self.buff:
            self.buff.stop_buff_timer()
        print("脚本已停止")
        
    def cleanup(self):
        if self.keyboard:
            self.keyboard.close()

def main():
    root = tk.Tk()
    gui = ConfigGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()