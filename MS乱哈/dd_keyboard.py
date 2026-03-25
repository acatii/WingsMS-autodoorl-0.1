import ctypes
import time

class DDKeyboard:
    def __init__(self):
        # 适配你的DD64.dll驱动，修改文件名
        self.dll_name = "DD64.dll"
        self.dd = None
        try:
            # 加载你的DD64.dll驱动
            self.dd = ctypes.windll.LoadLibrary(self.dll_name)
            # 驱动初始化，兼容DD通用初始化接口
            init_result = self.dd.DD_Init()
            if init_result != 1:
                raise Exception(f"驱动初始化失败，返回码：{init_result}，请检查驱动是否正确安装、是否以管理员权限运行")
            print(f"【成功】{self.dll_name} 驱动加载并初始化完成")
        except Exception as e:
            error_msg = f"""
【驱动加载失败！】
失败原因：{str(e)}
请按以下步骤排查：
1.  确保你的DD64.dll文件已经放在【WingsMS挂机脚本】文件夹里，和main.py同目录
2.  必须右键以【管理员身份】运行程序
3.  右键DD64.dll→属性，看右下角有没有【解除锁定】，有就勾选并确定
4.  确保你的DD64.dll是64位版本，和你的Python版本（64位）匹配
5.  暂时关闭杀毒软件，看是否被隔离/删除了dll文件
            """
            raise Exception(error_msg)
        
        # 全键盘按键映射，DD虚拟键盘通用键码表，无需修改
        self.key_map = {
            'A': 0x1E, 'B': 0x30, 'C': 0x2E, 'D': 0x20, 'E': 0x12,
            'F': 0x21, 'G': 0x22, 'H': 0x23, 'I': 0x17, 'J': 0x24,
            'K': 0x25, 'L': 0x26, 'M': 0x32, 'N': 0x31, 'O': 0x18,
            'P': 0x19, 'Q': 0x10, 'R': 0x13, 'S': 0x1F, 'T': 0x14,
            'U': 0x16, 'V': 0x2F, 'W': 0x11, 'X': 0x2D, 'Y': 0x15,
            'Z': 0x2C,
            '0': 0x0B, '1': 0x02, '2': 0x03, '3': 0x04, '4': 0x05,
            '5': 0x06, '6': 0x07, '7': 0x08, '8': 0x09, '9': 0x0A,
            'F1': 0x3B, 'F2': 0x3C, 'F3': 0x3D, 'F4': 0x3E,
            'F5': 0x3F, 'F6': 0x40, 'F7': 0x41, 'F8': 0x42,
            'F9': 0x43, 'F10': 0x44, 'F11': 0x57, 'F12': 0x58,
            'SPACE': 0x39, 'ENTER': 0x1C, 'SHIFT': 0x2A,
            'CTRL': 0x1D, 'ALT': 0x38, 'UP': 0xC8, 'DOWN': 0xD0,
            'LEFT': 0xCB, 'RIGHT': 0xCD
        }
    
    def key_down(self, key_code):
        """按键按下，兼容DD通用接口"""
        if self.dd:
            self.dd.DD_Key_Down(key_code)
        
    def key_up(self, key_code):
        """按键松开，兼容DD通用接口"""
        if self.dd:
            self.dd.DD_Key_Up(key_code)
        
    def key_press(self, key_name, duration=0.1):
        """单击按键（按下+松开），所有技能释放、移动都调用这个方法"""
        key_name_upper = key_name.upper()
        if key_name_upper in self.key_map:
            key_code = self.key_map[key_name_upper]
            self.key_down(key_code)
            time.sleep(duration)
            self.key_up(key_code)
        else:
            print(f"【警告】不支持的按键：{key_name}，请检查按键名称是否正确")
            
    def close(self):
        """释放驱动，程序关闭时调用"""
        if self.dd:
            try:
                self.dd.DD_UnInit()
                print("【成功】DD驱动已释放")
            except:
                pass