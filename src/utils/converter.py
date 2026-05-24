#!/usr/bin/env python3
"""
LSC to DDS/JPG Converter Core Module
Handles the conversion logic from LSC files to DDS and JPG formats.
"""

import os
from PIL import Image
import io


def convert_lsc_to_dds_bytes(lsc_data: bytes) -> bytes:
    """
    Convert LSC file bytes to DDS file bytes.
    
    Args:
        lsc_data: Raw bytes from LSC file
        
    Returns:
        Converted DDS bytes
    """
    result = []
    for byte in lsc_data:
        temp = (byte & 0x7) << 0x5
        byte >>= 0x3
        byte |= temp
        byte ^= 0xff
        result.append(byte)
    return bytes(result)


def dds_to_jpg(dds_data: bytes) -> Image.Image:
    """
    Convert DDS bytes to PIL Image (JPG compatible).
    
    Args:
        dds_data: Raw DDS bytes
        
    Returns:
        PIL Image object
    """
    image = Image.open(io.BytesIO(dds_data))
    # Convert to RGB if necessary (DDS might have alpha channel)
    if image.mode in ('RGBA', 'LA', 'P'):
        image = image.convert('RGB')
    elif image.mode == 'L':
        image = image.convert('RGB')
    return image


def convert_lsc_to_jpg(lsc_path: str, output_path: str = None) -> str:
    """
    Convert LSC file directly to JPG.
    Internally converts LSC -> DDS -> JPG automatically.
    
    Args:
        lsc_path: Path to input LSC file
        output_path: Path for output JPG file (optional, auto-generated if not provided)
        
    Returns:
        Path to the converted JPG file
    """
    if output_path is None:
        output_path = lsc_path.replace('.lsc', '.jpg')
    
    # Read LSC file
    with open(lsc_path, 'rb') as f:
        lsc_data = f.read()
    
    # Convert to DDS bytes
    dds_data = convert_lsc_to_dds_bytes(lsc_data)
    
    # Convert DDS to PIL Image
    image = dds_to_jpg(dds_data)
    
    # Save as JPG
    image.save(output_path, 'JPEG', quality=95)
    
    return output_path


def convert_lsc_to_dds(lsc_path: str, output_path: str = None) -> str:
    """
    Convert LSC file to DDS format.
    
    Args:
        lsc_path: Path to input LSC file
        output_path: Path for output DDS file (optional, auto-generated if not provided)
        
    Returns:
        Path to the converted DDS file
    """
    if output_path is None:
        output_path = lsc_path.replace('.lsc', '.dds')
    
    # Read LSC file
    with open(lsc_path, 'rb') as f:
        lsc_data = f.read()
    
    # Convert to DDS bytes
    dds_data = convert_lsc_to_dds_bytes(lsc_data)
    
    # Save DDS file
    with open(output_path, 'wb') as f:
        f.write(dds_data)
    
    return output_path


def batch_convert_lsc_to_jpg(
    input_path: str, 
    output_dir: str = None,
    output_format: str = 'jpg',
    callback=None
) -> list:
    """
    Batch convert LSC files to JPG/DDS format.
    
    Args:
        input_path: Path to file or folder containing LSC files
        output_dir: Output directory (optional, same as input if not provided)
        output_format: Output format ('jpg', 'dds', or 'both')
        callback: Optional callback function for progress updates (current, total, filename)
        
    Returns:
        List of output file paths
    """
    output_files = []
    
    if os.path.isfile(input_path):
        # Single file conversion
        files_to_convert = [input_path]
        base_output_dir = output_dir or os.path.dirname(input_path)
        if not base_output_dir:
            base_output_dir = '.'
    else:
        # Folder batch conversion
        files_to_convert = []
        base_output_dir = output_dir or input_path
        for root, _, files in os.walk(input_path):
            for file in files:
                if file.endswith('.lsc'):
                    files_to_convert.append(os.path.join(root, file))
    
    if not files_to_convert:
        return output_files
    
    total = len(files_to_convert)
    
    for idx, lsc_file in enumerate(files_to_convert):
        if callback:
            callback(idx + 1, total, os.path.basename(lsc_file))
        
        # Calculate relative path to maintain folder structure
        if os.path.isfile(input_path):
            rel_path = os.path.basename(lsc_file)
            rel_dir = ''
        else:
            rel_path = os.path.relpath(lsc_file, input_path)
            rel_dir = os.path.dirname(rel_path)
        
        # Create output subdirectory if needed
        if rel_dir:
            output_subdir = os.path.join(base_output_dir, rel_dir)
        else:
            output_subdir = base_output_dir
        os.makedirs(output_subdir, exist_ok=True)
        
        filename = os.path.basename(lsc_file)
        base_name = os.path.splitext(filename)[0]
        
        if output_format in ('jpg', 'both'):
            jpg_path = os.path.join(output_subdir, f"{base_name}.jpg")
            convert_lsc_to_jpg(lsc_file, jpg_path)
            output_files.append(jpg_path)
        
        if output_format in ('dds', 'both'):
            dds_path = os.path.join(output_subdir, f"{base_name}.dds")
            convert_lsc_to_dds(lsc_file, dds_path)
            output_files.append(dds_path)
    
    return output_files


def get_lsc_files_count(path: str) -> int:
    """
    Count LSC files in a path (file or folder).
    
    Args:
        path: Path to check
        
    Returns:
        Number of LSC files
    """
    if os.path.isfile(path):
        return 1 if path.endswith('.lsc') else 0
    
    count = 0
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith('.lsc'):
                count += 1
    return count
