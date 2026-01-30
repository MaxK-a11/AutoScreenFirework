"""
烟花动画软件 - 使用 tkinter Canvas 版本
彻底解决窗口位置问题
"""

import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
import threading
import time
import random
import math
import sys


class FireworkParticle:
    def __init__(self, canvas, x, y, color, velocity, angle, life):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color = color
        self.vx = velocity * math.cos(angle)
        self.vy = velocity * math.sin(angle)
        self.life = life
        self.max_life = life
        self.size = random.uniform(1.5, 3)
        self.id = None
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1
        if self.size > 0.3:
            self.size -= 0.03
            
    def draw(self):
        if self.life > 0 and self.size > 0:
            # 计算透明度
            alpha = int(255 * (self.life / self.max_life))
            # 将 RGB 转换为十六进制
            r, g, b = self.color
            color_hex = f'#{r:02x}{g:02x}{b:02x}'
            
            if self.id:
                self.canvas.delete(self.id)
            
            x1 = self.x - self.size
            y1 = self.y - self.size
            x2 = self.x + self.size
            y2 = self.y + self.size
            
            self.id = self.canvas.create_oval(x1, y1, x2, y2, fill=color_hex, outline=color_hex)
            return True
        else:
            if self.id:
                self.canvas.delete(self.id)
            return False
    
    def cleanup(self):
        if self.id:
            self.canvas.delete(self.id)


class Firework:
    def __init__(self, canvas, x, y, color):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color = color
        self.particles = []
        self.exploded = False
        self.explode_timer = random.randint(15, 25)
        self.vy = -random.uniform(3, 5)
        self.dead = False
        self.rocket_id = None
        
    def update(self):
        if not self.exploded:
            self.y += self.vy
            self.vy += 0.15
            self.explode_timer -= 1
            
            if self.explode_timer <= 0 or self.vy >= 0:
                self.explode()
                if self.rocket_id:
                    self.canvas.delete(self.rocket_id)
        else:
            for p in self.particles[:]:
                p.update()
                if not p.draw():
                    p.cleanup()
                    self.particles.remove(p)
            
            if len(self.particles) == 0:
                self.dead = True
    
    def explode(self):
        self.exploded = True
        particle_count = random.randint(20, 35)
        
        for _ in range(particle_count):
            angle = random.uniform(0, 2 * math.pi)
            velocity = random.uniform(1, 4)
            life = random.randint(30, 50)
            self.particles.append(FireworkParticle(
                self.canvas, self.x, self.y, self.color, velocity, angle, life
            ))
        
        for _ in range(5):
            angle = random.uniform(0, 2 * math.pi)
            velocity = random.uniform(0.5, 2)
            life = random.randint(15, 30)
            sparkle_color = (255, 255, random.randint(200, 255))
            self.particles.append(FireworkParticle(
                self.canvas, self.x, self.y, sparkle_color, velocity, angle, life
            ))
    
    def draw(self):
        if not self.exploded:
            if self.rocket_id:
                self.canvas.delete(self.rocket_id)
            # 绘制火箭
            x1, y1 = self.x - 2, self.y - 2
            x2, y2 = self.x + 2, self.y + 2
            r, g, b = self.color
            color_hex = f'#{r:02x}{g:02x}{b:02x}'
            self.rocket_id = self.canvas.create_oval(x1, y1, x2, y2, fill=color_hex, outline=color_hex)
            # 绘制尾迹
            self.canvas.create_line(self.x, self.y + 2, self.x, self.y + 10, fill='#ffaa00', width=2)
    
    def cleanup(self):
        if self.rocket_id:
            self.canvas.delete(self.rocket_id)
        for p in self.particles:
            p.cleanup()


class FireworkWindow:
    """使用 tkinter 的烟花窗口 - 位置完全可控"""
    def __init__(self, colors, duration=4000, width=900, height=150):
        self.colors = colors
        self.duration = duration
        self.width = width
        self.height = height
        self.fireworks = []
        self.running = False
        self.root = None
        self.canvas = None
        
    def run(self):
        if self.running:
            return
        self.running = True
        
        # 创建窗口
        self.root = tk.Toplevel()
        self.root.title("烟花动画")
        
        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 计算窗口位置 - 屏幕底部居中
        x = (screen_width - self.width) // 2
        y = screen_height - self.height - 50
        
        # 设置窗口位置和大小
        self.root.geometry(f"{self.width}x{self.height}+{x}+{y}")
        
        # 无边框窗口
        self.root.overrideredirect(True)
        
        # 始终置顶
        self.root.attributes('-topmost', True)
        
        # 创建 Canvas
        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, 
                                bg='black', highlightthickness=0)
        self.canvas.pack()
        
        # 点击关闭
        self.canvas.bind('<Button-1>', lambda e: self.close())
        
        # 启动动画
        self.animate()
        
        # 设置自动关闭
        self.root.after(self.duration, self.close)
        
    def animate(self):
        if not self.running or not self.root:
            return
        
        # 随机生成烟花
        if random.random() < 0.03:  # 3% 概率每帧生成
            x = random.randint(100, self.width - 100)
            y = self.height - 20
            color = random.choice(self.colors)
            self.fireworks.append(Firework(self.canvas, x, y, color))
        
        # 更新烟花
        for fw in self.fireworks[:]:
            fw.update()
            if not fw.exploded:
                fw.draw()
            if fw.dead:
                fw.cleanup()
                self.fireworks.remove(fw)
        
        # 继续动画
        if self.running:
            self.root.after(16, self.animate)  # 约60fps
    
    def close(self):
        self.running = False
        for fw in self.fireworks:
            fw.cleanup()
        if self.root:
            self.root.destroy()
            self.root = None


class FireworkApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("烟花动画定时器")
        self.root.geometry("550x620")
        self.root.resizable(True, True)
        
        self.interval = tk.IntVar(value=5)
        self.selected_colors = [(255, 50, 50), (50, 255, 50), (50, 50, 255), 
                                (255, 255, 50), (255, 50, 255), (50, 255, 255)]
        self.is_running = False
        self.timer_thread = None
        
        self.setup_ui()
        self.update_color_buttons()
        
    def setup_ui(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="烟花动画定时器", font=('微软雅黑', 20, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        time_frame = ttk.LabelFrame(main_frame, text="播放间隔设置", padding="15")
        time_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(time_frame, text="间隔时间（分钟）:", font=('微软雅黑', 11)).grid(row=0, column=0, sticky=tk.W)
        ttk.Spinbox(time_frame, from_=1, to=120, textvariable=self.interval, width=10, font=('微软雅黑', 11)).grid(row=0, column=1, padx=10)
        
        quick_frame = ttk.Frame(time_frame)
        quick_frame.grid(row=1, column=0, columnspan=2, pady=(10, 0))
        for i, t in enumerate([1, 5, 10, 15, 30, 60]):
            ttk.Button(quick_frame, text=f"{t}分钟", width=8, 
                      command=lambda x=t: self.interval.set(x)).grid(row=0, column=i, padx=3)
        
        color_frame = ttk.LabelFrame(main_frame, text="烟花颜色设置", padding="15")
        color_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.color_buttons_frame = ttk.Frame(color_frame)
        self.color_buttons_frame.grid(row=0, column=0, columnspan=2, pady=5)
        
        ttk.Button(color_frame, text="添加颜色", command=self.add_color).grid(row=1, column=0, pady=5, padx=5)
        ttk.Button(color_frame, text="随机颜色", command=self.random_colors).grid(row=1, column=1, pady=5, padx=5)
        
        preset_frame = ttk.Frame(color_frame)
        preset_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        presets = [
            ("经典", [(255, 50, 50), (50, 255, 50), (50, 50, 255)]),
            ("暖色", [(255, 100, 50), (255, 200, 50), (255, 50, 100)]),
            ("冷色", [(50, 100, 255), (100, 255, 255), (150, 50, 255)]),
            ("彩虹", [(255, 0, 0), (255, 165, 0), (255, 255, 0), (0, 255, 0), (0, 0, 255), (128, 0, 128)])
        ]
        for i, (name, colors) in enumerate(presets):
            ttk.Button(preset_frame, text=name, width=8, 
                      command=lambda c=colors: self.set_preset_colors(c)).grid(row=0, column=i, padx=3)
        
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        self.start_btn = ttk.Button(control_frame, text="开始", command=self.start_timer, width=15)
        self.start_btn.grid(row=0, column=0, padx=10)
        self.stop_btn = ttk.Button(control_frame, text="停止", command=self.stop_timer, 
                                   width=15, state='disabled')
        self.stop_btn.grid(row=0, column=1, padx=10)
        ttk.Button(control_frame, text="测试", command=self.test_firework, width=15).grid(row=0, column=2, padx=10)
        
        self.status_label = ttk.Label(main_frame, text="状态: 已停止", 
                                     font=('微软雅黑', 11), foreground='red')
        self.status_label.grid(row=4, column=0, columnspan=2, pady=10)
        
        self.countdown_label = ttk.Label(main_frame, text="下次播放: --:--", 
                                        font=('微软雅黑', 14, 'bold'), foreground='blue')
        self.countdown_label.grid(row=5, column=0, columnspan=2, pady=5)
        
        ttk.Label(main_frame, text="提示: 烟花动画将在屏幕下方播放，点击动画可提前关闭", 
                 font=('微软雅黑', 9), foreground='gray').grid(row=6, column=0, columnspan=2, pady=(10, 0))
    
    def update_color_buttons(self):
        for widget in self.color_buttons_frame.winfo_children():
            widget.destroy()
        for i, color in enumerate(self.selected_colors):
            hex_color = '#%02x%02x%02x' % color
            btn = tk.Button(self.color_buttons_frame, bg=hex_color, width=3, height=1,
                          relief=tk.RAISED, bd=2, command=lambda idx=i: self.remove_color(idx))
            btn.grid(row=0, column=i, padx=2)
    
    def add_color(self):
        color = colorchooser.askcolor(title="选择烟花颜色")[0]
        if color:
            self.selected_colors.append(tuple(int(c) for c in color))
            self.update_color_buttons()
    
    def remove_color(self, index):
        if len(self.selected_colors) > 1:
            self.selected_colors.pop(index)
            self.update_color_buttons()
        else:
            messagebox.showwarning("提示", "至少保留一种颜色！")
    
    def random_colors(self):
        self.selected_colors = [(random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)) 
                               for _ in range(6)]
        self.update_color_buttons()
    
    def set_preset_colors(self, colors):
        self.selected_colors = colors.copy()
        self.update_color_buttons()
    
    def start_timer(self):
        if not self.selected_colors:
            messagebox.showwarning("提示", "请至少选择一种颜色！")
            return
        self.is_running = True
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.status_label.config(text="状态: 运行中", foreground='green')
        self.timer_thread = threading.Thread(target=self.timer_loop, daemon=True)
        self.timer_thread.start()
    
    def stop_timer(self):
        self.is_running = False
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.status_label.config(text="状态: 已停止", foreground='red')
        self.countdown_label.config(text="下次播放: --:--")
    
    def timer_loop(self):
        interval_seconds = self.interval.get() * 60
        while self.is_running:
            for remaining in range(interval_seconds, 0, -1):
                if not self.is_running:
                    return
                minutes, seconds = remaining // 60, remaining % 60
                self.root.after(0, lambda m=minutes, s=seconds: 
                    self.countdown_label.config(text=f"下次播放: {m:02d}:{s:02d}"))
                time.sleep(1)
            if self.is_running:
                self.root.after(0, self.play_firework)
    
    def play_firework(self):
        try:
            fw_window = FireworkWindow(self.selected_colors)
            fw_window.run()
        except Exception as e:
            print(f"播放烟花时出错: {e}")
    
    def test_firework(self):
        if not self.selected_colors:
            messagebox.showwarning("提示", "请至少选择一种颜色！")
            return
        self.play_firework()
    
    def run(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        self.root.mainloop()


def main():
    try:
        FireworkApp().run()
    except Exception as e:
        messagebox.showerror("错误", f"程序启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
