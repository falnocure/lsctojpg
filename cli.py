#!/usr/bin/env python3
"""
LSC to DDS/JPG Converter - Command Line Interface
For users who prefer terminal-based conversion.
"""

import argparse
import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from utils.converter import (
    convert_lsc_to_jpg,
    convert_lsc_to_dds,
    batch_convert_lsc_to_jpg,
    get_lsc_files_count
)


def main():
    parser = argparse.ArgumentParser(
        description="Convert Lost Saga LSC texture files to DDS or JPG format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.lsc                    # Convert single file to JPG
  %(prog)s input.lsc -f dds             # Convert single file to DDS
  %(prog)s input.lsc -f both            # Convert to both JPG and DDS
  %(prog)s ./textures/ -o ./output/     # Convert folder to output directory
  %(prog)s ./textures/ -f jpg -q 90     # Convert with custom quality
        """
    )
    
    parser.add_argument(
        "input",
        help="Input LSC file or folder containing LSC files"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output directory (default: same as input)"
    )
    
    parser.add_argument(
        "-f", "--format",
        choices=["jpg", "dds", "both"],
        default="jpg",
        help="Output format (default: jpg)"
    )
    
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=95,
        choices=range(50, 101),
        metavar="50-100",
        help="JPG quality (default: 95)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show detailed output"
    )
    
    args = parser.parse_args()
    
    # Validate input
    if not os.path.exists(args.input):
        print(f"❌ Error: Input path '{args.input}' does not exist!")
        sys.exit(1)
    
    # Count files
    file_count = get_lsc_files_count(args.input)
    if file_count == 0:
        print("❌ No LSC files found!")
        sys.exit(1)
    
    print(f"📁 Input: {args.input}")
    print(f"📊 Found {file_count} LSC file(s)")
    print(f"📁 Output: {args.output or 'Same as input'}")
    print(f"🎨 Format: {args.format.upper()}")
    if args.format in ("jpg", "both"):
        print(f"📷 Quality: {args.quality}%")
    print()
    
    # Conversion callback
    def progress_callback(current, total, filename):
        percent = (current / total) * 100
        print(f"⏳ [{current}/{total}] {filename} ({percent:.1f}%)")
    
    try:
        # Run conversion
        output_files = batch_convert_lsc_to_jpg(
            args.input,
            args.output,
            args.format,
            callback=progress_callback if args.verbose or file_count > 1 else None
        )
        
        print()
        print(f"✅ Success! Converted {len(output_files)} file(s)")
        
        if args.verbose:
            print("\nOutput files:")
            for f in output_files:
                print(f"  - {f}")
                
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
