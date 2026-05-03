#!/usr/bin/env python3
"""
Classic Calculator 2000 - Professional Edition
Developed by FoxyDox Software
License: GNU General Public License v3
Platform: Windows & Linux
"""

import tkinter as tk
from tkinter import messagebox
import math
import threading
import sys
import platform
import subprocess

# Cross-platform sound support
SOUND_ENGINE = "none"

# Try different sound backends for cross-platform compatibility
try:
    import simpleaudio as sa
    import numpy as np
    SOUND_ENGINE = "simpleaudio"
    HAS_NUMPY = True
except ImportError:
    try:
        import numpy as np
        HAS_NUMPY = True
        try:
            import pygame
            pygame.mixer.init()
            SOUND_ENGINE = "pygame"
        except ImportError:
            SOUND_ENGINE = "none"
    except ImportError:
        try:
            import pygame
            pygame.mixer.init()
            SOUND_ENGINE = "pygame"
        except ImportError:
            if platform.system() == "Windows":
                try:
                    import winsound
                    SOUND_ENGINE = "winsound"
                except ImportError:
                    SOUND_ENGINE = "none"
            else:
                SOUND_ENGINE = "none"

class ClassicCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Classic Calculator 2000 - FoxyDox Software")
        self.root.resizable(False, False)
        self.root.configure(bg='#dcdcdc')
        
        # Set window icon (optional - uses default if not found)
        try:
            self.root.iconbitmap('calculator.ico')
        except:
            pass
        
        # Calculator state
        self.current_input = ""
        self.previous_input = ""
        self.operation = None
        self.new_number = True
        self.memory = 0
        
        # Sound settings
        self.sound_enabled = True
        
        # Generate sound waves for better audio
        self.generate_sound_waves()
        
        # Create GUI
        self.create_display()
        self.create_buttons()
        self.create_menu()
        
        # Bind keyboard keys
        self.bind_keyboard()
        
        # Set window position
        self.center_window(340, 450)
        
        # Show startup message
        self.show_startup_status()
        
    def show_startup_status(self):
        """Show sound engine status on startup"""
        if SOUND_ENGINE == "simpleaudio":
            self.status_var.set("✓ High-quality audio engine")
        elif SOUND_ENGINE == "pygame":
            self.status_var.set("✓ Pygame audio engine")
        elif SOUND_ENGINE == "winsound":
            self.status_var.set("✓ Windows native audio")
        else:
            self.status_var.set("ℹ Audio disabled (no sound)")
        
        self.root.after(3000, lambda: self.status_var.set(""))
    
    def generate_sound_waves(self):
        """Generate professional beep sound waves for calculator"""
        self.beep_wave = None
        self.error_wave = None
        
        if HAS_NUMPY:
            try:
                # Calculator beep sound (crisp, 1200Hz, 80ms)
                sample_rate = 44100
                duration = 0.08
                frequency = 1200
                
                t = np.linspace(0, duration, int(sample_rate * duration))
                wave = 0.3 * np.sin(2 * np.pi * frequency * t)
                
                # Add envelope for professional sound
                envelope = np.exp(-8 * t)
                wave = wave * envelope
                
                self.beep_wave = (wave * 32767).astype(np.int16)
                
                # Error sound (lower pitch, 400Hz, 150ms)
                duration_error = 0.15
                frequency_error = 400
                t_error = np.linspace(0, duration_error, int(sample_rate * duration_error))
                wave_error = 0.3 * np.sin(2 * np.pi * frequency_error * t_error)
                envelope_error = np.exp(-5 * t_error)
                wave_error = wave_error * envelope_error
                self.error_wave = (wave_error * 32767).astype(np.int16)
                
            except:
                pass
    
    def center_window(self, width, height):
        """Center the window on screen"""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def bind_keyboard(self):
        """Bind keyboard keys for professional workflow"""
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Delete>', lambda e: self.clear_entry())
        self.root.bind('<Return>', lambda e: self.button_click('='))
        self.root.bind('<Escape>', lambda e: self.clear_all())
        self.root.bind('<Key>', self.keyboard_input)
        
        # Linux-specific keyboard handling
        if platform.system() != "Windows":
            self.root.bind('<KP_Enter>', lambda e: self.button_click('='))
    
    def keyboard_input(self, event):
        """Handle keyboard input cross-platform"""
        key = event.char
        if key.isdigit() or key in ['.', '+', '-', '*', '/', '%']:
            self.button_click(key)
    
    def play_typing_sound(self):
        """Play authentic calculator beep sound (cross-platform)"""
        if not self.sound_enabled:
            return
            
        def generate_beep():
            try:
                if SOUND_ENGINE == "simpleaudio" and self.beep_wave is not None:
                    play_obj = sa.play_buffer(self.beep_wave, 1, 2, 44100)
                    # Let it play naturally
                    
                elif SOUND_ENGINE == "pygame" and self.beep_wave is not None:
                    sound = pygame.sndarray.make_sound(self.beep_wave)
                    sound.play()
                    
                elif SOUND_ENGINE == "winsound" and platform.system() == "Windows":
                    import winsound
                    winsound.Beep(1200, 80)
                    
                else:
                    # Linux fallback - use terminal bell
                    if platform.system() != "Windows":
                        sys.stdout.write('\a')
                        sys.stdout.flush()
                        
            except Exception:
                pass
        
        threading.Thread(target=generate_beep, daemon=True).start()
    
    def play_error_sound(self):
        """Play error sound for invalid operations"""
        if not self.sound_enabled:
            return
            
        def generate_error():
            try:
                if SOUND_ENGINE == "simpleaudio" and self.error_wave is not None:
                    play_obj = sa.play_buffer(self.error_wave, 1, 2, 44100)
                    
                elif SOUND_ENGINE == "pygame" and self.error_wave is not None:
                    sound = pygame.sndarray.make_sound(self.error_wave)
                    sound.play()
                    
                elif SOUND_ENGINE == "winsound" and platform.system() == "Windows":
                    import winsound
                    winsound.Beep(400, 200)
                    
                else:
                    if platform.system() != "Windows":
                        sys.stdout.write('\a\a')
                        sys.stdout.flush()
                        
            except Exception:
                pass
        
        threading.Thread(target=generate_error, daemon=True).start()
    
    def create_display(self):
        """Create calculator display with retro styling"""
        # Display frame
        display_frame = tk.Frame(self.root, bg='#8b9dc3', relief=tk.SUNKEN, bd=3)
        display_frame.pack(pady=10, padx=10, fill=tk.BOTH)
        
        # Main display
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.display = tk.Entry(
            display_frame, 
            textvariable=self.display_var,
            font=('Courier New', 20, 'bold'),
            bg='#c0c0c0',
            fg='#000000',
            relief=tk.SUNKEN,
            bd=3,
            justify='right',
            state='readonly'
        )
        self.display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Status display
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        
        self.status_label = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=('Courier New', 8),
            bg='#dcdcdc',
            fg='#000000'
        )
        self.status_label.pack()
    
    def create_buttons(self):
        """Create calculator buttons with classic 2000s style"""
        button_frame = tk.Frame(self.root, bg='#dcdcdc')
        button_frame.pack(pady=5, padx=10)
        
        # Button layout
        buttons = [
            ('MC', 0, 0), ('MR', 0, 1), ('M+', 0, 2), ('M-', 0, 3),
            ('C', 1, 0), ('CE', 1, 1), ('⌫', 1, 2), ('/', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('0', 5, 0), ('00', 5, 1), ('.', 5, 2), ('=', 5, 3),
            ('√', 6, 0), ('x²', 6, 1), ('1/x', 6, 2), ('+/-', 6, 3)
        ]
        
        # Create buttons
        for text, row, col in buttons:
            if text in ['=', 'C', 'CE', '⌫']:
                bg_color = '#ff9933'
            elif text in ['+', '-', '*', '/', '%', '√', 'x²', '1/x', '+/-']:
                bg_color = '#b0b0b0'
            else:
                bg_color = '#e0e0e0'
                
            btn = tk.Button(
                button_frame,
                text=text,
                font=('Courier New', 12, 'bold'),
                bg=bg_color,
                fg='#000000',
                relief=tk.RAISED,
                bd=2,
                width=5,
                height=1,
                command=lambda x=text: self.button_click(x)
            )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky='nsew')
            
            # Hover effect
            btn.bind('<Enter>', lambda e, b=btn: b.configure(relief=tk.SUNKEN))
            btn.bind('<Leave>', lambda e, b=btn: b.configure(relief=tk.RAISED))
        
        # Configure grid
        for i in range(7):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)
    
    def create_menu(self):
        """Create application menu"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Clear All (C)", command=self.clear_all)
        file_menu.add_command(label="Clear Entry (CE)", command=self.clear_entry)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Settings menu
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Settings", menu=settings_menu)
        settings_menu.add_command(label="Toggle Sound", command=self.toggle_sound)
        settings_menu.add_separator()
        settings_menu.add_command(label="Keyboard Shortcuts", command=self.show_shortcuts)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    def show_shortcuts(self):
        """Display keyboard shortcuts"""
        shortcuts = """╔════════════════════════════════════════╗
║     KEYBOARD SHORTCUTS                  ║
╠════════════════════════════════════════╣
║ Numbers 0-9    : Type numbers          ║
║ Decimal .      : Decimal point         ║
║ + - * / %      : Operations            ║
║ Enter/Return   : Calculate (=)         ║
║ Backspace      : Delete last character ║
║ Delete         : Clear Entry (CE)      ║
║ Escape         : Clear All (C)         ║
╚════════════════════════════════════════╝

Tip: You can type directly without 
clicking buttons on both Windows & Linux!"""
        
        messagebox.showinfo("Keyboard Shortcuts", shortcuts)
    
    def show_about(self):
        """Professional about dialog"""
        about_text = f"""╔══════════════════════════════════════════════════╗
║         CLASSIC CALCULATOR 2000 v2.0            ║
║        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━         ║
║                                                  ║
║  Developed by: FoxyDox Software                 ║
║  License: GNU General Public License v3         ║
║  Copyright: © 2026 FoxyDox Software             ║
║                                                  ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                  ║
║  Platform Support:                              ║
║  • Windows (10, 11, and Server)                 ║
║  • Linux (All major distributions)              ║
║  • True cross-platform compatibility            ║
║                                                  ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                  ║
║  About:                                         ║
║  Classic Calculator delivers authentic retro    ║
║  computing experience from the 2000s era.       ║
║  This application can serve as the default      ║
║  calculator for custom Linux distributions      ║
║  while providing Windows users with a           ║
║  nostalgic alternative to modern apps.          ║
║                                                  ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                  ║
║  Technical Information:                         ║
║  • Sound Engine: {SOUND_ENGINE.upper():14}      ║
║  • OS Platform: {platform.system():14}          ║
║  • Python Version: {platform.python_version():14}║
║                                                  ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                  ║
║  Features:                                      ║
║  • Retro Windows 2000/XP visual design          ║
║  • Authentic mechanical beep sounds             ║
║  • Full keyboard navigation                     ║
║  • Memory functions (MC, MR, M+, M-)            ║
║  • Scientific functions (√, x², 1/x)            ║
║  • Backspace & error handling                   ║
║                                                  ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                  ║
║  Perfect for:                                   ║
║  • Custom Linux distributions                   ║
║  • Retro computing enthusiasts                  ║
║  • Educational environments                     ║
║  • Windows users wanting nostalgia             ║
║                                                  ║
╚══════════════════════════════════════════════════╝

Experience the nostalgia of classic computing!

For support and source code:
https://github.com/foxydox/classic-calculator"""
        
        messagebox.showinfo("About Classic Calculator - FoxyDox Software", about_text)
    
    def toggle_sound(self):
        """Toggle sound effects on/off"""
        self.sound_enabled = not self.sound_enabled
        status = "ON ✓" if self.sound_enabled else "OFF ✗"
        self.status_var.set(f"Sound: {status}")
        if self.sound_enabled:
            self.play_typing_sound()
        
        self.root.after(2000, lambda: self.status_var.set("Ready"))
    
    def backspace(self):
        """Delete last character"""
        self.play_typing_sound()
        
        if "Error" in self.display_var.get():
            self.clear_all()
            return
        
        if self.new_number and self.current_input:
            self.current_input = ""
            self.new_number = True
        
        if self.current_input and len(self.current_input) > 0:
            self.current_input = self.current_input[:-1]
            
            if not self.current_input:
                self.current_input = ""
                self.display_var.set("0")
                self.new_number = True
            else:
                self.update_display()
                
            self.status_var.set("⌫ Deleted")
            self.root.after(1500, lambda: self.status_var.set("Ready"))
    
    def button_click(self, value):
        """Handle button clicks"""
        self.play_typing_sound()
        
        if value == '⌫':
            self.backspace()
            return
        
        if value.isdigit() or value == '.' or value == '00':
            self.handle_number(value)
        elif value in ['+', '-', '*', '/', '%']:
            self.handle_operation(value)
        elif value == '=':
            self.calculate_result()
        elif value == 'C':
            self.clear_all()
        elif value == 'CE':
            self.clear_entry()
        elif value == '√':
            self.square_root()
        elif value == 'x²':
            self.square()
        elif value == '1/x':
            self.reciprocal()
        elif value == '+/-':
            self.negate()
        elif value in ['MC', 'MR', 'M+', 'M-']:
            self.handle_memory(value)
    
    def handle_number(self, value):
        """Handle number input"""
        if self.new_number:
            self.current_input = ""
            self.new_number = False
        
        if value == '00':
            if self.current_input == "0":
                return
            self.current_input += "00"
        else:
            if value == '.' and '.' in self.current_input:
                return
            if self.current_input == "0" and value != '.':
                self.current_input = value
            else:
                self.current_input += value
        
        self.update_display()
    
    def handle_operation(self, op):
        """Handle operation input"""
        if self.current_input:
            if self.operation and not self.new_number:
                self.calculate_result()
            self.previous_input = self.current_input
            self.operation = op
            self.new_number = True
            self.status_var.set(f"{self.previous_input} {self.operation}")
    
    def calculate_result(self):
        """Calculate and display result"""
        if not self.operation or not self.previous_input or not self.current_input:
            return
        
        try:
            prev = float(self.previous_input)
            curr = float(self.current_input)
            result = None
            
            if self.operation == '+':
                result = prev + curr
            elif self.operation == '-':
                result = prev - curr
            elif self.operation == '*':
                result = prev * curr
            elif self.operation == '/':
                if curr == 0:
                    raise ZeroDivisionError
                result = prev / curr
            elif self.operation == '%':
                result = prev % curr
            
            if result is not None:
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                
                self.current_input = str(result)
                self.update_display()
                self.operation = None
                self.previous_input = ""
                self.new_number = True
                self.status_var.set("")
                
        except ZeroDivisionError:
            self.display_var.set("Error: Division by zero")
            self.play_error_sound()
            self.root.after(1500, lambda: self.clear_all())
        except Exception:
            self.display_var.set("Error")
            self.play_error_sound()
            self.root.after(1500, lambda: self.clear_all())
    
    def square_root(self):
        """Calculate square root"""
        if self.current_input:
            try:
                value = float(self.current_input)
                if value < 0:
                    raise ValueError
                result = math.sqrt(value)
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                self.current_input = str(result)
                self.update_display()
                self.new_number = True
            except ValueError:
                self.display_var.set("Error: Invalid input")
                self.play_error_sound()
                self.root.after(1500, lambda: self.clear_all())
    
    def square(self):
        """Calculate square"""
        if self.current_input:
            value = float(self.current_input)
            result = value * value
            if result == int(result):
                result = int(result)
            else:
                result = round(result, 10)
            self.current_input = str(result)
            self.update_display()
            self.new_number = True
    
    def reciprocal(self):
        """Calculate reciprocal (1/x)"""
        if self.current_input:
            try:
                value = float(self.current_input)
                if value == 0:
                    raise ZeroDivisionError
                result = 1 / value
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                self.current_input = str(result)
                self.update_display()
                self.new_number = True
            except ZeroDivisionError:
                self.display_var.set("Error: Division by zero")
                self.play_error_sound()
                self.root.after(1500, lambda: self.clear_all())
    
    def negate(self):
        """Toggle positive/negative"""
        if self.current_input and self.current_input != "0":
            if self.current_input.startswith('-'):
                self.current_input = self.current_input[1:]
            else:
                self.current_input = '-' + self.current_input
            self.update_display()
    
    def clear_all(self):
        """Clear everything (C)"""
        self.current_input = ""
        self.previous_input = ""
        self.operation = None
        self.new_number = True
        self.display_var.set("0")
        self.status_var.set("Cleared")
        self.root.after(1500, lambda: self.status_var.set("Ready"))
    
    def clear_entry(self):
        """Clear current entry only (CE)"""
        self.current_input = ""
        self.new_number = True
        self.display_var.set("0")
        self.status_var.set("Entry cleared")
        self.root.after(1500, lambda: self.status_var.set("Ready"))
    
    def handle_memory(self, command):
        """Handle memory operations"""
        if command == 'MC':
            self.memory = 0
            self.status_var.set("Memory cleared")
        elif command == 'MR':
            self.current_input = str(self.memory)
            self.update_display()
            self.new_number = True
            self.status_var.set("Memory recalled")
        elif command == 'M+':
            if self.current_input:
                self.memory += float(self.current_input)
                self.status_var.set("Added to memory")
        elif command == 'M-':
            if self.current_input:
                self.memory -= float(self.current_input)
                self.status_var.set("Subtracted from memory")
        
        self.root.after(1500, lambda: self.status_var.set("Ready"))
    
    def update_display(self):
        """Update the display with current input"""
        if not self.current_input:
            self.display_var.set("0")
        else:
            if len(self.current_input) > 20:
                self.current_input = self.current_input[:20]
            self.display_var.set(self.current_input)

def main():
    """Main entry point"""
    root = tk.Tk()
    app = ClassicCalculator(root)
    
    # Print startup information
    print("\n" + "="*50)
    print("Classic Calculator 2000 - FoxyDox Software")
    print("="*50)
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Sound Engine: {SOUND_ENGINE.upper()}")
    print(f"Python Version: {platform.python_version()}")
    print("="*50)
    
    if SOUND_ENGINE == "none":
        print("\n⚠ For best audio experience, install:")
        print("  pip install simpleaudio numpy")
        print("  OR")
        print("  pip install pygame numpy")
    
    print("\n✓ Calculator ready! Press keys or click buttons.\n")
    
    root.mainloop()

if __name__ == "__main__":
    main()