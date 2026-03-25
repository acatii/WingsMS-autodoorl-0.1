import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import time

class ConfigGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("WingsMS冒险岛私服 自动化挂机助手 小白专属版")
        self.root.geometry("750x850")
        self.root.resizable(False, False)
        
        # WingsMS专属默认配置，无需手动修改，界面内设置即可
        self.config = {
            'attack_skills': [],
            'buff_skills': [],
            'mark_color_range': ([0, 100, 100], [10, 255, 255]),
            'monster_template': '',
            'character_name_template': '',
            'screen_width': 1366,
            'character_y': 400,
            'min_mark_area': 100,
            'monster_threshold': 0.7,
            'monster_search_area': None,
            'current_direction': 'RIGHT'
        }
        
        self.bot = None
        self.create_widgets()
        
    def create_widgets(self):
        # ========== 1. 窗口选择区域 ==========
        frame_window = ttk.LabelFrame(self.root, text="第一步：WingsMS游戏窗口绑定")
        frame_window.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(frame_window, text="游戏窗口：").grid(row=0, column=0, padx=5, pady=5)
        self.window_combo = ttk.Combobox(frame_window, width=45)
        self.window_combo.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_window, text="刷新窗口列表", command=self.refresh_windows).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(frame_window, text="一键绑定窗口", command=self.bind_window).grid(row=0, column=3, padx=5, pady=5)
        
        self.bind_status_label = ttk.Label(frame_window, text="未绑定", foreground="red")
        self.bind_status_label.grid(row=0, column=4, padx=5, pady=5)
        
        # ========== 2. 攻击技能设置 ==========
        frame_attack = ttk.LabelFrame(self.root, text="第二步：攻击技能设置（1-5个自由设置）")
        frame_attack.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(frame_attack, text="攻击技能按键（比如A、Q、CTRL、F1，不填则不启用）：").pack(pady=5)
        self.attack_frame = ttk.Frame(frame_attack)
        self.attack_frame.pack()
        self.attack_entries = []
        for i in range(5):
            ttk.Label(self.attack_frame, text=f"技能{i+1}：").grid(row=0, column=i*2, padx=3)
            entry = ttk.Entry(self.attack_frame, width=8)
            entry.grid(row=0, column=i*2+1, padx=3)
            self.attack_entries.append(entry)
        
        # ========== 3. 状态buff技能设置 ==========
        frame_buff = ttk.LabelFrame(self.root, text="第三步：状态buff技能设置（1-5个自由设置，不填则不启用）")
        frame_buff.pack(fill="x", padx=10, pady=5)
        
        self.buff_entries = []
        self.buff_interval_entries = []
        # 优化为最多5个buff技能，适配你的需求
        for i in range(5):
            row_frame = ttk.Frame(frame_buff)
            row_frame.pack(fill="x", padx=5, pady=3)
            ttk.Label(row_frame, text=f"buff技能{i+1}按键：").pack(side="left", padx=5)
            entry = ttk.Entry(row_frame, width=8)
            entry.pack(side="left", padx=3)
            self.buff_entries.append(entry)
            
            ttk.Label(row_frame, text="释放间隔（秒）：").pack(side="left", padx=15)
            interval_entry = ttk.Entry(row_frame, width=10)
            interval_entry.insert(0, "60")
            interval_entry.pack(side="left", padx=3)
            self.buff_interval_entries.append(interval_entry)
        
        # ========== 4. 模板图片选择 ==========
        frame_template = ttk.LabelFrame(self.root, text="第四步：模板图片选择")
        frame_template.pack(fill="x", padx=10, pady=5)
        
        # 角色名字模板
        row_name = ttk.Frame(frame_template)
        row_name.pack(fill="x", padx=5, pady=3)
        ttk.Label(row_name, text="角色名字模板图片：").pack(side="left", padx=5)
        self.name_template_label = ttk.Label(row_name, text="未选择", foreground="red")
        self.name_template_label.pack(side="left", padx=5)
        ttk.Button(row_name, text="选择图片", command=self.select_name_template).pack(side="left", padx=5)
        ttk.Label(row_name, text="（截图角色脚下的名字，保存为png图片）").pack(side="left", padx=10)
        
        # 怪物模板
        row_monster = ttk.Frame(frame_template)
        row_monster.pack(fill="x", padx=5, pady=3)
        ttk.Label(row_monster, text="怪物模板图片：").pack(side="left", padx=5)
        self.monster_template_label = ttk.Label(row_monster, text="未选择", foreground="red")
        self.monster_template_label.pack(side="left", padx=5)
        ttk.Button(row_monster, text="选择图片", command=self.select_monster_template).pack(side="left", padx=5)
        ttk.Label(row_monster, text="（截图要打的怪物，保存为png图片）").pack(side="left", padx=10)
        
        # ========== 5. 启动停止按钮 ==========
        frame_btn = ttk.Frame(self.root)
        frame_btn.pack(fill="x", padx=10, pady=20)
        
        self.start_btn = ttk.Button(
            frame_btn, text="启动脚本", command=self.start_script, state='disabled'
        )
        self.start_btn.pack(side="left", expand=True, padx=20, ipady=5)
        
        self.stop_btn = ttk.Button(
            frame_btn, text="停止脚本", command=self.stop_script, state='disabled'
        )
        self.stop_btn.pack(side="right", expand=True, padx=20, ipady=5)
        
        # ========== 6. 日志显示 ==========
        frame_log = ttk.LabelFrame(self.root, text="运行日志")
        frame_log.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.log_text = tk.Text(frame_log, height=12, state='disabled')
        self.log_text.pack(fill="both", expand=True, padx=5, pady=5)
    
    # 窗口相关方法
    def refresh_windows(self):
        from window_manager import WindowManager
        wm = WindowManager()
        windows = wm.get_window_list()
        self.window_combo['values'] = [f"{hwnd} - {title}" for hwnd, title in windows]
        if windows:
            self.window_combo.current(0)
        self.log_print("窗口列表已刷新，WingsMS窗口已优先置顶")
    
    def bind_window(self):
        from window_manager import WindowManager
        selected = self.window_combo.get()
        if not selected:
            messagebox.showwarning("警告", "请先选择WingsMS游戏窗口！")
            return
        
        # 提取窗口标题关键词
        title_keyword = selected.split(" - ", 1)[1]
        self.wm = WindowManager()
        if self.wm.bind_window(title_keyword):
            self.bind_status_label.config(text="已绑定", foreground="green")
            self.start_btn.config(state='normal')
            # 自动更新窗口尺寸，适配WingsMS分辨率
            rect = self.wm.get_window_rect()
            self.config['screen_width'] = rect['width']
            self.config['character_y'] = rect['height'] // 2
            self.log_print(f"窗口绑定成功！窗口分辨率：{rect['width']}x{rect['height']}")
        else:
            messagebox.showerror("错误", "窗口绑定失败！")
    
    # 图片选择方法
    def select_name_template(self):
        filename = filedialog.askopenfilename(filetypes=[("PNG图片", "*.png"), ("JPG图片", "*.jpg")])
        if filename:
            self.config['character_name_template'] = filename
            self.name_template_label.config(text="已选择", foreground="green")
            self.log_print(f"角色名字模板已选择")
    
    def select_monster_template(self):
        filename = filedialog.askopenfilename(filetypes=[("PNG图片", "*.png"), ("JPG图片", "*.jpg")])
        if filename:
            self.config['monster_template'] = filename
            self.monster_template_label.config(text="已选择", foreground="green")
            self.log_print(f"怪物模板已选择")
    
    # 脚本启动停止
    def start_script(self):
        # 校验攻击技能配置
        self.config['attack_skills'] = [
            e.get().strip().upper() for e in self.attack_entries if e.get().strip()
        ]
        
        if len(self.config['attack_skills']) < 1:
            messagebox.showwarning("警告", "请至少设置1个攻击技能！")
            return
            
        if len(self.config['attack_skills']) > 5:
            messagebox.showwarning("警告", "攻击技能最多设置5个！")
            return
            
        # 校验buff技能配置
        self.config['buff_skills'] = []
        for i, entry in enumerate(self.buff_entries):
            key = entry.get().strip().upper()
            if key:
                try:
                    interval = float(self.buff_interval_entries[i].get())
                    if interval <= 0:
                        messagebox.showwarning("警告", "buff间隔必须大于0秒！")
                        return
                    self.config['buff_skills'].append({
                        'key': key,
                        'interval': interval
                    })
                except:
                    messagebox.showwarning("警告", "buff间隔必须是数字！")
                    return
                
        if len(self.config['buff_skills']) > 5:
            messagebox.showwarning("警告", "状态技能最多设置5个！")
            return
            
        # 校验模板图片
        if not self.config['monster_template']:
            messagebox.showwarning("警告", "请选择怪物模板图片！")
            return
            
        # 初始化脚本
        from main import MapleStoryBot
        self.bot = MapleStoryBot()
        if not self.bot.initialize(self.config, self.wm):
            messagebox.showerror("错误", "脚本初始化失败！")
            return
            
        # 启动脚本
        self.bot.start()
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.log_print("脚本已启动！开始自动挂机")
        messagebox.showinfo("提示", "脚本已启动！WingsMS窗口可最小化后台运行")
    
    def stop_script(self):
        if self.bot:
            self.bot.stop()
            self.bot.cleanup()
            self.bot = None
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.log_print("脚本已停止")
        messagebox.showinfo("提示", "脚本已停止！")
    
    # 日志打印
    def log_print(self, text):
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {text}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')