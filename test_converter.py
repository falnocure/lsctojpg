#!/usr/bin/env python3
"""
Test script for LSC to DDS/JPG Converter core logic.
Creates a sample LSC file and tests the conversion.
"""

import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from utils.converter import (
    convert_lsc_to_dds_bytes,
    convert_lsc_to_jpg,
    convert_lsc_to_dds,
    batch_convert_lsc_to_jpg,
    get_lsc_files_count
)


def create_sample_lsc(filename):
    """Create a sample LSC file for testing (simulated DDS header + data)."""
    # Minimal valid DDS header for a 4x4 RGBA texture
    dds_header = bytearray(128)  # DDS header is 128 bytes
    
    # Magic number 'DDS '
    dds_header[0:4] = [0x44, 0x44, 0x53, 0x20]
    # Header size (124)
    dds_header[4:8] = [0x7C, 0x00, 0x00, 0x00]
    # Flags (width, height, pixelFormat, linearSize)
    dds_header[8:12] = [0x07, 0x00, 0x00, 0x00]
    # Height (4)
    dds_header[12:16] = [0x04, 0x00, 0x00, 0x00]
    # Width (4)
    dds_header[16:20] = [0x04, 0x00, 0x00, 0x00]
    # Pitch/LinearSize
    dds_header[20:24] = [0x10, 0x00, 0x00, 0x00]
    # Pixel format size (32)
    dds_header[72:76] = [0x20, 0x00, 0x00, 0x00]
    # Pixel format flags (RGBA)
    dds_header[76:80] = [0x41, 0x00, 0x00, 0x00]
    # RGB bit count (32)
    dds_header[80:84] = [0x20, 0x00, 0x00, 0x00]
    # R mask
    dds_header[84:88] = [0x00, 0x00, 0xFF, 0x00]
    # G mask
    dds_header[88:92] = [0x00, 0xFF, 0x00, 0x00]
    # B mask
    dds_header[92:96] = [0xFF, 0x00, 0x00, 0x00]
    # A mask
    dds_header[96:100] = [0x00, 0x00, 0x00, 0xFF]
    
    # Add some dummy pixel data (4x4 pixels, 32-bit each)
    pixel_data = bytes([0x00, 0x00, 0x00, 0xFF] * 16)  # 16 black pixels
    
    # Reverse the conversion to get LSC data
    lsc_data = []
    for byte in bytes(dds_header) + pixel_data:
        byte ^= 0xff
        temp = (byte >> 0x5) & 0x7
        byte = (byte << 0x3) & 0xFF
        byte |= temp
        lsc_data.append(byte)
    
    with open(filename, 'wb') as f:
        f.write(bytes(lsc_data))
    
    print(f"✅ Created sample LSC file: {filename}")
    return filename


def test_conversion():
    """Test the conversion functions."""
    print("=" * 50)
    print("🧪 Testing LSC to DDS/JPG Converter")
    print("=" * 50)
    
    # Create test file
    test_lsc = "test_sample.lsc"
    create_sample_lsc(test_lsc)
    
    # Test 1: LSC to DDS
    print("\n[Test 1] Converting LSC → DDS...")
    try:
        dds_output = convert_lsc_to_dds(test_lsc)
        if os.path.exists(dds_output):
            size = os.path.getsize(dds_output)
            print(f"✅ DDS conversion successful: {dds_output} ({size} bytes)")
        else:
            print(f"❌ DDS file not created")
    except Exception as e:
        print(f"❌ DDS conversion failed: {e}")
    
    # Test 2: LSC to JPG
    print("\n[Test 2] Converting LSC → JPG...")
    try:
        jpg_output = convert_lsc_to_jpg(test_lsc)
        if os.path.exists(jpg_output):
            size = os.path.getsize(jpg_output)
            print(f"✅ JPG conversion successful: {jpg_output} ({size} bytes)")
        else:
            print(f"❌ JPG file not created")
    except Exception as e:
        print(f"❌ JPG conversion failed: {e}")
    
    # Test 3: Batch conversion
    print("\n[Test 3] Testing batch conversion...")
    try:
        output_files = batch_convert_lsc_to_jpg(
            test_lsc,
            output_format='both',
            callback=lambda c, t, f: print(f"  Progress: {f} ({c}/{t})")
        )
        print(f"✅ Batch conversion: {len(output_files)} file(s) created")
    except Exception as e:
        print(f"❌ Batch conversion failed: {e}")
    
    # Test 4: File count
    print("\n[Test 4] Testing file count...")
    count = get_lsc_files_count(test_lsc)
    print(f"✅ LSC files count: {count}")
    
    # Cleanup
    print("\n[Cleanup] Removing test files...")
    for f in [test_lsc, test_lsc.replace('.lsc', '.dds'), test_lsc.replace('.lsc', '.jpg')]:
        if os.path.exists(f):
            os.remove(f)
            print(f"  Removed: {f}")
    
    print("\n" + "=" * 50)
    print("✅ All tests completed!")
    print("=" * 50)


if __name__ == "__main__":
    test_conversion()
