import cv2
import numpy as np
import pyautogui

class VisionSystem:
    def __init__(self, window_manager):
        self.wm = window_manager
        self.character_name_template = None
        self.mark_color = None
        
    def capture_window(self):
        """后台截取游戏窗口，无需切到游戏前台，最小化也能生效"""
        rect = self.wm.get_window_rect()
        if rect:
            screenshot = pyautogui.screenshot(
                region=(rect['left'], rect['top'], rect['width'], rect['height'])
            )
            return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        return None
    
    def set_character_name_template(self, template_path):
        """设置角色名字模板，界面里选图片即可"""
        self.character_name_template = cv2.imread(template_path)
        
    def find_character_name(self, threshold=0.8):
        """识别角色脚下的名字，定位角色位置"""
        if self.character_name_template is None:
            return None
            
        frame = self.capture_window()
        if frame is None:
            return None
            
        result = cv2.matchTemplate(
            frame, 
            self.character_name_template, 
            cv2.TM_CCOEFF_NORMED
        )
        
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        if max_val >= threshold:
            return {
                'found': True,
                'location': max_loc,
                'confidence': max_val
            }
        return {'found': False}
    
    def find_mark_color(self, color_range, min_area=100):
        """识别小地图上的路径颜色，自动巡逻用"""
        frame = self.capture_window()
        if frame is None:
            return None
            
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower = np.array(color_range[0])
        upper = np.array(color_range[1])
        mask = cv2.inRange(hsv, lower, upper)
        
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        mark_positions = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area >= min_area:
                M = cv2.moments(cnt)
                if M['m00'] > 0:
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])
                    mark_positions.append((cx, cy))
                    
        return mark_positions
    
    def detect_monster(self, template_path, threshold=0.7, search_area=None):
        """检测怪物，遇怪自动攻击用"""
        frame = self.capture_window()
        if frame is None:
            return False
            
        template = cv2.imread(template_path)
        if template is None:
            return False
            
        if search_area:
            frame = frame[search_area[1]:search_area[3], search_area[0]:search_area[2]]
            
        result = cv2.matchTemplate(frame, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        return max_val >= threshold