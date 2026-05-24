#!/usr/bin/env python3
"""
LSC to DDS/JPG Converter - Professional GUI
Simple, clean interface with folder selection.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import threading
from datetime import datetime

import sys
import importlib.util

# Import converter module - handle both development and PyInstaller
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    base_path = sys._MEIPASS
    converter_path = os.path.join(base_path, 'src', 'utils', 'converter.py')
else:
    # Running as script
    base_path = os.path.dirname(__file__)
    converter_path = os.path.join(base_path, '..', 'utils', 'converter.py')

spec = importlib.util.spec_from_file_location("converter", converter_path)
converter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(converter)


class ConverterApp(ctk.CTk):
    """Professional LSC to DDS/JPG Converter Application."""
    
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("LSC Converter Pro - Lost Saga Texture Converter")
        self.geometry("1000x650")
        self.minsize(900, 600)
        
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Variables
        self.input_path = None
        self.output_dir = None
        self.output_format = "jpg"
        self.preview_image = None
        self.is_converting = False
        self.file_list = []
        
        # Setup UI
        self._create_ui()
        
    def _create_ui(self):
        """Create the complete user interface."""
        
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Header
        self._create_header()
        
        # Main content area
        self._create_main_content()
        
        # Status bar
        self._create_status_bar()
        
    def _create_header(self):
        """Create application header."""
        header_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=20, pady=15)
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text="🎨 LSC Converter Pro",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        title_label.pack(side="left", anchor="w")
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Convert Lost Saga LSC textures to JPG/DDS",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        subtitle_label.pack(side="left", anchor="w", padx=(15, 0), pady=(6, 0))
        
    def _create_main_content(self):
        """Create main content area."""
        
        # Left panel - Controls
        left_panel = ctk.CTkFrame(self, corner_radius=10)
        left_panel.grid(row=1, column=0, sticky="nsew", padx=(20, 10), pady=10)
        left_panel.grid_columnconfigure(0, weight=1)
        
        self._create_folder_section(left_panel)
        self._create_options_section(left_panel)
        self._create_file_list_section(left_panel)
        
        # Right panel - Preview
        right_panel = ctk.CTkFrame(self, corner_radius=10)
        right_panel.grid(row=1, column=1, sticky="nsew", padx=(10, 20), pady=10)
        right_panel.grid_columnconfigure(0, weight=1)
        right_panel.grid_rowconfigure(0, weight=1)
        
        self._create_preview_section(right_panel)
        
    def _create_folder_section(self, parent):
        """Create folder selection section."""
        frame = ctk.CTkFrame(parent)
        frame.grid(row=0, column=0, sticky="ew", padx=15, pady=15)
        frame.grid_columnconfigure(1, weight=1)
        
        # Section title
        ctk.CTkLabel(
            frame,
            text="📁 Select Folders",
            font=ctk.CTkFont(size=16, weight="bold")
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 12))
        
        # Input folder
        ctk.CTkLabel(
            frame,
            text="LSC Folder:",
            width=90,
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).grid(row=1, column=0, sticky="w", pady=8)
        
        self.input_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Select folder containing .lsc files",
            state="disabled",
            height=40
        )
        self.input_entry.grid(row=1, column=1, sticky="ew", padx=8, pady=8)
        
        self.btn_browse_input = ctk.CTkButton(
            frame,
            text="📂 Browse Folder",
            width=140,
            height=40,
            command=self._browse_input,
            font=ctk.CTkFont(size=13)
        )
        self.btn_browse_input.grid(row=1, column=2, padx=8, pady=8)
        
        # Output folder
        ctk.CTkLabel(
            frame,
            text="Output Folder:",
            width=90,
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).grid(row=2, column=0, sticky="w", pady=8)
        
        self.output_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Same as input (optional)",
            state="disabled",
            height=40
        )
        self.output_entry.grid(row=2, column=1, sticky="ew", padx=8, pady=8)
        
        self.btn_browse_output = ctk.CTkButton(
            frame,
            text="📁 Choose Output",
            width=140,
            height=40,
            command=self._browse_output,
            font=ctk.CTkFont(size=13)
        )
        self.btn_browse_output.grid(row=2, column=2, padx=8, pady=8)
        
    def _create_options_section(self, parent):
        """Create conversion options section."""
        frame = ctk.CTkFrame(parent)
        frame.grid(row=1, column=0, sticky="ew", padx=15, pady=10)
        frame.grid_columnconfigure(0, weight=1)
        
        # Section title
        ctk.CTkLabel(
            frame,
            text="⚙️ Output Options",
            font=ctk.CTkFont(size=16, weight="bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Output format
        format_frame = ctk.CTkFrame(frame)
        format_frame.grid(row=1, column=0, sticky="ew", pady=5)
        format_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        ctk.CTkLabel(
            format_frame,
            text="Convert to:",
            font=ctk.CTkFont(size=13)
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))
        
        self.format_var = ctk.StringVar(value="jpg")
        
        self.radio_jpg = ctk.CTkRadioButton(
            format_frame,
            text="📷 JPG Only",
            variable=self.format_var,
            value="jpg",
            font=ctk.CTkFont(size=13)
        )
        self.radio_jpg.grid(row=1, column=0, sticky="w", padx=5, pady=5)
        
        self.radio_dds = ctk.CTkRadioButton(
            format_frame,
            text="🎮 DDS Only",
            variable=self.format_var,
            value="dds",
            font=ctk.CTkFont(size=13)
        )
        self.radio_dds.grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        self.radio_both = ctk.CTkRadioButton(
            format_frame,
            text="📦 Both (JPG + DDS)",
            variable=self.format_var,
            value="both",
            font=ctk.CTkFont(size=13)
        )
        self.radio_both.grid(row=1, column=2, sticky="w", padx=5, pady=5)
        
        # Quality slider
        quality_frame = ctk.CTkFrame(frame)
        quality_frame.grid(row=2, column=0, sticky="ew", pady=10)
        quality_frame.grid_columnconfigure(1, weight=1)
        
        ctk.CTkLabel(
            quality_frame,
            text="JPG Quality:",
            font=ctk.CTkFont(size=13)
        ).grid(row=0, column=0, sticky="w", padx=5)
        
        self.quality_slider = ctk.CTkSlider(
            quality_frame,
            from_=50,
            to=100,
            number_of_steps=10,
            command=self._on_quality_change
        )
        self.quality_slider.grid(row=0, column=1, sticky="ew", padx=10)
        self.quality_slider.set(95)
        
        self.quality_label = ctk.CTkLabel(
            quality_frame,
            text="95%",
            font=ctk.CTkFont(size=13, weight="bold"),
            width=45
        )
        self.quality_label.grid(row=0, column=2, padx=5)
        
    def _create_file_list_section(self, parent):
        """Create file list section."""
        frame = ctk.CTkFrame(parent)
        frame.grid(row=2, column=0, sticky="nsew", padx=15, pady=10)
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)
        
        # Header
        header_frame = ctk.CTkFrame(frame)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        
        ctk.CTkLabel(
            header_frame,
            text="📄 Files Found",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(side="left")
        
        self.lbl_file_count = ctk.CTkLabel(
            header_frame,
            text="0 files",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.lbl_file_count.pack(side="right")
        
        # File list
        self.file_listbox = ctk.CTkScrollableFrame(
            frame,
            label_text="Select a folder to see LSC files"
        )
        self.file_listbox.grid(row=1, column=0, sticky="nsew")
        
    def _create_preview_section(self, parent):
        """Create image preview section."""
        frame = ctk.CTkFrame(parent)
        frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(0, weight=1)
        
        # Title
        ctk.CTkLabel(
            frame,
            text="👁️ Preview",
            font=ctk.CTkFont(size=15, weight="bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Preview area
        self.preview_container = ctk.CTkFrame(frame, fg_color="#1a1a2e")
        self.preview_container.grid(row=1, column=0, sticky="nsew")
        self.preview_container.grid_columnconfigure(0, weight=1)
        self.preview_container.grid_rowconfigure(0, weight=1)
        
        self.preview_label = ctk.CTkLabel(
            self.preview_container,
            text="📁\n\nSelect an LSC file from the list\nto preview",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        self.preview_label.grid(row=0, column=0, sticky="nsew")
        
    def _create_status_bar(self):
        """Create status bar at bottom."""
        status_frame = ctk.CTkFrame(self, corner_radius=0, height=70)
        status_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=20, pady=(10, 15))
        status_frame.grid_columnconfigure(0, weight=1)
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(status_frame, height=10, corner_radius=5)
        self.progress_bar.grid(row=0, column=0, sticky="ew", padx=20, pady=(15, 8))
        self.progress_bar.set(0)
        
        # Status label and button
        status_bottom = ctk.CTkFrame(status_frame, fg_color="transparent")
        status_bottom.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 10))
        status_bottom.grid_columnconfigure(0, weight=1)
        
        self.status_label = ctk.CTkLabel(
            status_bottom,
            text="Ready - Select LSC folder to begin",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        self.status_label.grid(row=0, column=0, sticky="w", padx=10)
        
        self.btn_convert = ctk.CTkButton(
            status_bottom,
            text="🚀 Start Conversion",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            width=220,
            command=self._start_conversion,
            state="disabled",
            fg_color="#28a745",
            hover_color="#218838"
        )
        self.btn_convert.grid(row=0, column=1, padx=10)
        
    def _browse_input(self):
        """Browse for input folder."""
        directory = filedialog.askdirectory(
            title="Select Folder with LSC Files",
            initialdir=os.path.expanduser("~")
        )
        
        if directory:
            self._load_folder(directory)
            
    def _browse_output(self):
        """Browse for output directory."""
        directory = filedialog.askdirectory(
            title="Select Output Folder",
            initialdir=self.input_path if self.input_path else os.path.expanduser("~")
        )
        if directory:
            self.output_dir = directory
            self.output_entry.configure(state="normal")
            self.output_entry.delete(0, "end")
            self.output_entry.insert(0, directory)
            self.output_entry.configure(state="disabled")
            
    def _load_folder(self, path):
        """Load LSC folder."""
        self.input_path = path
        
        # Update entry
        self.input_entry.configure(state="normal")
        self.input_entry.delete(0, "end")
        self.input_entry.insert(0, path)
        self.input_entry.configure(state="disabled")
        
        # Get file list
        self.file_list = []
        for root, _, files in os.walk(path):
            for f in files:
                if f.endswith('.lsc'):
                    self.file_list.append(os.path.join(root, f))
        
        count = len(self.file_list)
        self.lbl_file_count.configure(text=f"{count} files")
        
        # Update file list UI
        self._update_file_list()
        
        if count > 0:
            self.status_label.configure(text=f"Found {count} LSC file(s) in {path}")
            self.btn_convert.configure(state="normal")
        else:
            self.status_label.configure(text=f"No LSC files found in {path}")
            self.btn_convert.configure(state="disabled")
        
    def _update_file_list(self):
        """Update the file list display."""
        # Clear existing
        for widget in self.file_listbox.winfo_children():
            widget.destroy()
        
        if not self.file_list:
            ctk.CTkLabel(
                self.file_listbox,
                text="No LSC files found",
                font=ctk.CTkFont(size=13),
                text_color="gray"
            ).pack(pady=20)
            return
        
        # Add files
        for i, file_path in enumerate(self.file_list[:50]):  # Show first 50
            name = os.path.basename(file_path)
            
            item_frame = ctk.CTkFrame(self.file_listbox)
            item_frame.pack(fill="x", pady=2, padx=5)
            
            ctk.CTkLabel(
                item_frame,
                text=f"📄 {name}",
                font=ctk.CTkFont(size=12),
                anchor="w"
            ).pack(side="left", fill="x", expand=True)
            
            # Preview button
            ctk.CTkButton(
                item_frame,
                text="👁️ Preview",
                width=80,
                height=28,
                command=lambda p=file_path: self._load_preview(p)
            ).pack(side="right", padx=2)
        
        if len(self.file_list) > 50:
            ctk.CTkLabel(
                self.file_listbox,
                text=f"... and {len(self.file_list) - 50} more files",
                font=ctk.CTkFont(size=11),
                text_color="gray"
            ).pack(pady=5)
            
    def _load_preview(self, lsc_path):
        """Load and display preview of LSC file."""
        try:
            # Read and convert
            with open(lsc_path, 'rb') as f:
                lsc_data = f.read()
            
            dds_data = converter.convert_lsc_to_dds_bytes(lsc_data)
            image = converter.dds_to_jpg(dds_data)
            
            # Resize for preview
            preview_size = (450, 450)
            image.thumbnail(preview_size, Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            self.preview_image = ImageTk.PhotoImage(image)
            
            # Update preview
            self.preview_label.configure(
                text=f"📷 {os.path.basename(lsc_path)}\n{image.size[0]} × {image.size[1]} px",
                image=self.preview_image,
                compound="top"
            )
            
        except Exception as e:
            self.preview_label.configure(
                text=f"❌ Preview Error:\n{str(e)}",
                image=""
            )
            
    def _on_quality_change(self, value):
        """Handle quality slider change."""
        self.quality_label.configure(text=f"{int(value)}%")
        
    def _start_conversion(self):
        """Start the conversion process."""
        if self.is_converting:
            return
            
        if not self.input_path:
            messagebox.showerror("Error", "Please select an input folder first!")
            return
        
        # Confirm
        count = len(self.file_list)
        result = messagebox.askyesno(
            "Confirm Conversion",
            f"Convert {count} file(s) to {self.output_format.upper()}?\n\n"
            f"Output: {self.output_dir or 'Same as input'}\n"
            f"Quality: {int(self.quality_slider.get())}%"
        )
        
        if not result:
            return
        
        self.is_converting = True
        self.btn_convert.configure(
            state="disabled",
            text="⏳ Converting..."
        )
        
        # Run in background
        thread = threading.Thread(target=self._run_conversion, daemon=True)
        thread.start()
        
    def _run_conversion(self):
        """Run conversion in background thread."""
        try:
            converted_count = 0
            
            def progress_callback(current, total, filename):
                progress = current / total
                self.after(0, self.progress_bar.set, progress)
                self.after(0, self.status_label.configure,
                          text=f"Converting: {filename} ({current}/{total})")
                
            output_path = self.output_entry.get() if self.output_entry.get() else None
            
            # Convert
            output_files = converter.batch_convert_lsc_to_jpg(
                self.input_path,
                output_path,
                self.output_format,
                callback=progress_callback
            )
            
            converted_count = len(output_files)
            
            # Calculate size
            total_size = sum(os.path.getsize(f) for f in output_files if os.path.exists(f))
            size_mb = total_size / (1024 * 1024)
            
            # Update UI
            self.after(0, self._on_conversion_complete, converted_count, size_mb)
            
        except Exception as e:
            self.after(0, self._on_conversion_error, str(e))
            
    def _on_conversion_complete(self, count, size_mb):
        """Handle conversion completion."""
        self.is_converting = False
        self.btn_convert.configure(
            state="normal",
            text="🚀 Start Conversion"
        )
        self.progress_bar.set(1.0)
        
        self.status_label.configure(
            text=f"✅ Completed! {count} file(s) converted ({size_mb:.1f} MB)"
        )
        
        messagebox.showinfo(
            "Success! 🎉",
            f"Conversion completed successfully!\n\n"
            f"✅ {count} file(s) converted\n"
            f"📦 Total size: {size_mb:.1f} MB\n"
            f"📁 Output: {self.output_dir or self.input_path}"
        )
        
    def _on_conversion_error(self, error_msg):
        """Handle conversion error."""
        self.is_converting = False
        self.btn_convert.configure(
            state="normal",
            text="🚀 Start Conversion"
        )
        self.progress_bar.set(0)
        
        self.status_label.configure(text="❌ Error occurred")
        
        messagebox.showerror("Conversion Error", f"An error occurred:\n{error_msg}")


def main():
    """Main entry point."""
    app = ConverterApp()
    app.mainloop()


if __name__ == "__main__":
    main()
