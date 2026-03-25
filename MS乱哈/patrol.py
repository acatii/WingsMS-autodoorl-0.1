import time
import random

class PatrolSystem:
    def __init__(self, vision, keyboard, config):
        self.vision = vision
        self.keyboard = keyboard
        self.config = config
        self.is_patrolling = False
        self.current_mark_index = 0
        
    def start_patrol(self):
        self.is_patrolling = True
        print("开始自动巡逻...")
        
    def stop_patrol(self):
        self.is_patrolling = False
        print("停止巡逻")
        
    def patrol_loop(self):
        """巡逻主循环，无需手动修改"""
        while self.is_patrolling:
            marks = self.vision.find_mark_color(
                self.config['mark_color_range'],
                self.config['min_mark_area']
            )
            
            if marks and len(marks) > 0:
                target = marks[self.current_mark_index % len(marks)]
                self.move_to_target(target)
                self.current_mark_index += 1
            else:
                self.keep_moving()
                
            # 检测到怪物立即进入战斗，优先级高于巡逻
            if self.vision.detect_monster(
                self.config['monster_template'],
                self.config['monster_threshold'],
                self.config['monster_search_area']
            ):
                self.handle_combat()
                
            time.sleep(0.1)
    
    def move_to_target(self, target):
        """自动走到目标点，无需手动修改"""
        screen_width = self.config['screen_width']
        current_x = screen_width // 2
        
        if target[0] < current_x - 50:
            self.keyboard.key_press('LEFT', 0.15)
        elif target[0] > current_x + 50:
            self.keyboard.key_press('RIGHT', 0.15)
            
        if target[1] < self.config['character_y'] - 50:
            self.keyboard.key_press('UP', 0.1)
        elif target[1] > self.config['character_y'] + 50:
            self.keyboard.key_press('DOWN', 0.1)
    
    def keep_moving(self):
        """找不到路径时持续移动，无需手动修改"""
        direction = self.config.get('current_direction', 'RIGHT')
        self.keyboard.key_press(direction, 0.2)
        
    def handle_combat(self):
        """打怪逻辑，打完自动继续巡逻，无需手动修改"""
        print("发现怪物，开始攻击!")
        
        # 按顺序释放攻击技能
        for skill_key in self.config['attack_skills']:
            self.keyboard.key_press(skill_key, 0.1)
            time.sleep(0.2)
            
        time.sleep(1.0)
        
        # 怪物未消灭则继续攻击
        while self.vision.detect_monster(
            self.config['monster_template'],
            self.config['monster_threshold'],
            self.config['monster_search_area']
        ):
            for skill_key in self.config['attack_skills']:
                self.keyboard.key_press(skill_key, 0.1)
                time.sleep(0.2)
            time.sleep(0.5)
            
        print("怪物消灭，继续巡逻")