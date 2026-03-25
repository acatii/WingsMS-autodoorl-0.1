import time
import threading

class BuffSystem:
    def __init__(self, keyboard, config):
        self.keyboard = keyboard
        self.config = config
        self.buff_thread = None
        self.is_running = False
        
    def start_buff_timer(self):
        """启动buff定时器，每个技能单独计时，互不干扰"""
        self.is_running = True
        self.buff_thread = threading.Thread(target=self.buff_loop)
        self.buff_thread.daemon = True
        self.buff_thread.start()
        
    def stop_buff_timer(self):
        self.is_running = False
        if self.buff_thread:
            self.buff_thread.join()
            
    def buff_loop(self):
        last_buff_time = {}
        
        while self.is_running:
            current_time = time.time()
            
            # 支持最多5个buff技能，每个独立判断
            for buff in self.config['buff_skills']:
                skill_key = buff['key']
                interval = buff['interval']
                last_time = last_buff_time.get(skill_key, 0)
                
                # 到时间自动释放buff
                if current_time - last_time >= interval:
                    self.cast_buff(skill_key)
                    last_buff_time[skill_key] = current_time
                    
            time.sleep(1.0)
            
    def cast_buff(self, skill_key):
        print(f"释放状态技能: {skill_key}")
        self.keyboard.key_press(skill_key, 0.1)
        time.sleep(0.3)