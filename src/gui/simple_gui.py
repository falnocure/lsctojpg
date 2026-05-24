#!/usr/bin/env python3
"""
LSC to JPG Converter - Simple & Clean GUI
Auto-convert LSC to JPG, DDS is temporary only.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import threading
import sys
import traceback
import importlib.util

# Enable debug mode
DEBUG = True

def log_error(message, error=None):
    """Log error to file for debugging."""
    try:
        with open("error_log.txt", "a", encoding="utf-8") as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"ERROR: {message}\n")
            if error:
                f.write(f"Details: {str(error)}\n")
                f.write(f"Traceback:\n{traceback.format_exc()}\n")
            f.write(f"{'='*60}\n")
    except:
        pass

def log_info(message):
    """Log info to file."""
    try:
        with open("info_log.txt", "a", encoding="utf-8") as f:
            f.write(f"{message}\n")
    except:
        pass

# Clear old logs
try:
    open("error_log.txt", "w").close()
    open("info_log.txt", "w").close()
except:
    pass

log_info("Starting LSC to JPG Converter...")

# Import converter module
try:
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
        converter_path = os.path.join(base_path, 'src', 'utils', 'converter.py')
    else:
        base_path = os.path.dirname(os.path.dirname(__file__))
        converter_path = os.path.join(base_path, 'utils', 'converter.py')
    
    log_info(f"Looking for converter at: {converter_path}")
    
    if not os.path.exists(converter_path):
        raise FileNotFoundError(f"Converter module not found at: {converter_path}")
    
    spec = importlib.util.spec_from_file_location("converter", converter_path)
    converter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(converter)
    
    log_info("Converter module loaded successfully!")
    
except Exception as e:
    log_error("Failed to load converter module", e)
    print(f"ERROR: {e}")
    input("Press Enter to exit...")
    sys.exit(1)


class SimpleConverterApp(ctk.CTk):
    """Simple and Clean LSC to JPG Converter."""
    
    def __init__(self):
        try:
            log_info("Initializing application...")
            super().__init__()
            log_info("CTk window created successfully!")
            
            # Window config
            self.title("LSC to JPG Converter")
            self.geometry("700x500")
            self.minsize(650, 450)
            self.resizable(True, True)
            
            # Theme
            ctk.set_appearance_mode("dark")
            ctk.set_default_color_theme("blue")
            log_info("Theme set successfully!")
            
            # Variables
            self.input_folder = None
            self.output_folder = None
            self.is_converting = False
            
            # Build UI
            self._build_ui()
            
            log_info("Application initialized successfully!")
            
        except Exception as e:
            log_error("Failed to initialize application", e)
            messagebox.showerror("Initialization Error", 
                               f"Failed to start application:\n{str(e)}\n\n"
                               f"Check error_log.txt for details.")
            self.destroy()
            raise
        
    def _build_ui(self):
        """Build simple and clean UI."""
        try:
            log_info("Building UI...")
            
            # Main container
            self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
            self.main_frame.pack(fill="both", expand=True, padx=30, pady=30)
            log_info("Main frame created")
            
            # Title
            title = ctk.CTkLabel(
                self.main_frame,
                text="🎨 LSC to JPG Converter",
                font=ctk.CTkFont(size=24, weight="bold")
            )
            title.pack(pady=(0, 5))
            log_info("Title label created")
            
            subtitle = ctk.CTkLabel(
                self.main_frame,
                text="Convert Lost Saga textures automatically",
                font=ctk.CTkFont(size=13),
                text_color="gray"
            )
            subtitle.pack(pady=(0, 25))
            log_info("Subtitle label created")
            
            # Input folder
            self._create_folder_selector(
                parent=self.main_frame,
                label="📁 LSC Folder:",
                placeholder="Select folder with .lsc files",
                button_text="Browse",
                entry_attr="input_entry",
                browse_command=self._browse_input
            )
            log_info("Input folder selector created")
            
            # Output folder
            self._create_folder_selector(
                parent=self.main_frame,
                label="📁 Output Folder:",
                placeholder="Select output folder for JPG files",
                button_text="Browse",
                entry_attr="output_entry",
                browse_command=self._browse_output
            )
            log_info("Output folder selector created")
            
            # Quality setting
            quality_frame = ctk.CTkFrame(self.main_frame)
            quality_frame.pack(fill="x", pady=20)
            
            ctk.CTkLabel(
                quality_frame,
                text="JPG Quality:",
                font=ctk.CTkFont(size=14)
            ).pack(side="left", padx=5)
            
            self.quality_slider = ctk.CTkSlider(
                quality_frame,
                from_=70,
                to=100,
                number_of_steps=6,
                command=self._on_quality_change
            )
            self.quality_slider.pack(side="left", fill="x", expand=True, padx=10)
            self.quality_slider.set(95)
            
            self.quality_label = ctk.CTkLabel(
                quality_frame,
                text="95%",
                font=ctk.CTkFont(size=14, weight="bold"),
                width=50
            )
            self.quality_label.pack(side="left", padx=5)
            log_info("Quality slider created")
            
            # File count
            self.file_count_label = ctk.CTkLabel(
                self.main_frame,
                text="Files: 0",
                font=ctk.CTkFont(size=14),
                text_color="gray"
            )
            self.file_count_label.pack(pady=10)
            
            # Progress
            self.progress = ctk.CTkProgressBar(self.main_frame, height=12)
            self.progress.pack(fill="x", pady=15)
            self.progress.set(0)
            
            self.status_label = ctk.CTkLabel(
                self.main_frame,
                text="Ready",
                font=ctk.CTkFont(size=13),
                text_color="gray"
            )
            self.status_label.pack(pady=(0, 20))
            
            # Convert button
            self.convert_btn = ctk.CTkButton(
                self.main_frame,
                text="🚀 Convert to JPG",
                font=ctk.CTkFont(size=18, weight="bold"),
                height=55,
                command=self._start_convert,
                state="disabled",
                fg_color="#28a745",
                hover_color="#218838"
            )
            self.convert_btn.pack(fill="x")
            log_info("Convert button created")
            
            log_info("UI building completed successfully!")
            
        except Exception as e:
            log_error("Failed to build UI", e)
            raise
        
    def _create_folder_selector(self, parent, label, placeholder, button_text, entry_attr, browse_command):
        """Create a folder selector row."""
        frame = ctk.CTkFrame(parent)
        frame.pack(fill="x", pady=8)
        
        ctk.CTkLabel(
            frame,
            text=label,
            font=ctk.CTkFont(size=14, weight="bold"),
            width=120,
            anchor="w"
        ).pack(side="left", padx=(0, 10))
        
        entry = ctk.CTkEntry(
            frame,
            placeholder_text=placeholder,
            state="disabled",
            height=45
        )
        entry.pack(side="left", fill="x", expand=True)
        setattr(self, entry_attr, entry)
        
        btn = ctk.CTkButton(
            frame,
            text=button_text,
            width=100,
            height=45,
            command=browse_command,
            font=ctk.CTkFont(size=14)
        )
        btn.pack(side="left", padx=(10, 0))
        
    def _browse_input(self):
        """Browse input folder."""
        folder = filedialog.askdirectory(
            title="Select LSC Folder",
            initialdir=os.path.expanduser("~")
        )
        if folder:
            self.input_folder = folder
            self.input_entry.configure(state="normal")
            self.input_entry.delete(0, "end")
            self.input_entry.insert(0, folder)
            self.input_entry.configure(state="disabled")
            
            # Count files
            count = self._count_lsc_files(folder)
            self.file_count_label.configure(text=f"Files: {count}")
            
            if count > 0:
                self.status_label.configure(text=f"Found {count} LSC files")
                self.convert_btn.configure(state="normal")
            else:
                self.status_label.configure(text="No LSC files found!")
                self.convert_btn.configure(state="disabled")
                
    def _browse_output(self):
        """Browse output folder."""
        folder = filedialog.askdirectory(
            title="Select Output Folder",
            initialdir=self.input_folder if self.input_folder else os.path.expanduser("~")
        )
        if folder:
            self.output_folder = folder
            self.output_entry.configure(state="normal")
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, folder)
            self.output_entry.configure(state="disabled")
            
    def _count_lsc_files(self, folder):
        """Count LSC files in folder."""
        count = 0
        try:
            for f in os.listdir(folder):
                if f.endswith('.lsc'):
                    count += 1
        except:
            pass
        return count
        
    def _on_quality_change(self, value):
        """Quality slider changed."""
        self.quality_label.configure(text=f"{int(value)}%")
        
    def _start_convert(self):
        """Start conversion."""
        if self.is_converting:
            return
            
        if not self.input_folder:
            messagebox.showerror("Error", "Please select LSC folder!")
            return
            
        if not self.output_folder:
            messagebox.showerror("Error", "Please select output folder!")
            return
            
        # Confirm
        count = self._count_lsc_files(self.input_folder)
        result = messagebox.askyesno(
            "Confirm",
            f"Convert {count} LSC files to JPG?\n\n"
            f"Input: {self.input_folder}\n"
            f"Output: {self.output_folder}\n"
            f"Quality: {int(self.quality_slider.get())}%"
        )
        
        if not result:
            return
            
        self.is_converting = True
        self.convert_btn.configure(
            state="disabled",
            text="⏳ Converting..."
        )
        
        # Run in thread
        thread = threading.Thread(target=self._convert, daemon=True)
        thread.start()
        
    def _convert(self):
        """Run conversion."""
        try:
            log_info("Starting conversion...")
            quality = int(self.quality_slider.get())
            
            # Get all LSC files
            lsc_files = [
                os.path.join(self.input_folder, f)
                for f in os.listdir(self.input_folder)
                if f.endswith('.lsc')
            ]
            
            total = len(lsc_files)
            converted = 0
            
            for i, lsc_path in enumerate(lsc_files):
                filename = os.path.basename(lsc_path)
                base_name = os.path.splitext(filename)[0]
                
                # Update progress
                progress = (i + 1) / total
                self.after(0, self.progress.set, progress)
                self.after(0, self.status_label.configure,
                          text=f"Converting: {filename} ({i+1}/{total})")
                
                # Convert LSC → DDS (temp)
                with open(lsc_path, 'rb') as f:
                    lsc_data = f.read()
                
                dds_data = converter.convert_lsc_to_dds_bytes(lsc_data)
                
                # DDS → JPG (pass bytes directly, not BytesIO!)
                img = converter.dds_to_jpg(dds_data)
                
                # Save JPG
                jpg_path = os.path.join(self.output_folder, f"{base_name}.jpg")
                img.save(jpg_path, 'JPEG', quality=quality)
                
                converted += 1
                log_info(f"Converted: {filename}")
                
            # Done
            self.after(0, self._on_done, converted)
            log_info(f"Conversion completed: {converted} files")
            
        except Exception as e:
            log_error("Conversion failed", e)
            self.after(0, self._on_error, str(e))
            
    def _on_done(self, count):
        """Conversion done."""
        self.is_converting = False
        self.convert_btn.configure(
            state="normal",
            text="🚀 Convert to JPG"
        )
        self.progress.set(1.0)
        self.status_label.configure(text=f"✅ Done! {count} files converted")
        
        messagebox.showinfo(
            "Success! 🎉",
            f"Converted {count} LSC files to JPG!\n\n"
            f"Output folder:\n{self.output_folder}"
        )
        
    def _on_error(self, error_msg):
        """Error occurred."""
        self.is_converting = False
        self.convert_btn.configure(
            state="normal",
            text="🚀 Convert to JPG"
        )
        self.progress.set(0)
        self.status_label.configure(text="❌ Error")
        
        messagebox.showerror("Error", f"Conversion failed:\n{error_msg}")


def main():
    """Main entry point."""
    try:
        log_info("Creating application...")
        app = SimpleConverterApp()
        log_info("Application created, starting main loop...")
        app.mainloop()
        log_info("Application closed normally")
    except Exception as e:
        log_error("Fatal error in main()", e)
        messagebox.showerror("Fatal Error", 
                           f"Application crashed:\n{str(e)}\n\n"
                           f"Check error_log.txt for details.")
        sys.exit(1)


if __name__ == "__main__":
    main()
