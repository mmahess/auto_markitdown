import os
import sys
import time
from colorama import init, Fore, Style
from markitdown import MarkItDown

# Force standard streams to use UTF-8 on Windows
if sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
if sys.stderr.encoding.lower() != 'utf-8':
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Initialize colorama for Windows ANSI coloring support
init(autoreset=True)

def print_banner():
    banner = f"""
{Fore.CYAN}==================================================
{Fore.CYAN}          MarkItDown Drag-and-Drop Tool          
{Fore.CYAN}==================================================
"""
    print(banner)

def get_unique_filename(directory, filename):
    """
    Generate a unique filename in the given directory if a file with the same name exists,
    by appending (1), (2), etc.
    """
    base, ext = os.path.splitext(filename)
    dest_path = os.path.join(directory, filename)
    counter = 1
    
    while os.path.exists(dest_path):
        new_filename = f"{base} ({counter}){ext}"
        dest_path = os.path.join(directory, new_filename)
        counter += 1
        
    return dest_path

def main():
    print_banner()
    
    args = sys.argv[1:]
    if not args:
        print(f"{Fore.YELLOW}No files provided.")
        print(f"To convert documents, drag and drop one or more files onto this tool.")
        print(f"Example formats: PDF, DOCX, XLSX, PPTX, HTML, etc.\n")
        # Exit with a non-zero code so the batch file pauses for inspection
        sys.exit(1)
        
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(script_dir, "output")
    
    # Ensure output directory exists
    try:
        os.makedirs(output_dir, exist_ok=True)
    except Exception as e:
        print(f"{Fore.RED}Error creating output directory: {e}")
        sys.exit(1)
        
    print(f"{Fore.LIGHTBLACK_EX}Output folder: {output_dir}\n")
    
    # Initialize MarkItDown converter
    try:
        md = MarkItDown()
    except Exception as e:
        print(f"{Fore.RED}Failed to initialize MarkItDown converter: {e}")
        sys.exit(1)
        
    total_files = len(args)
    successful = 0
    failed = 0
    
    for index, file_path in enumerate(args, 1):
        if not os.path.exists(file_path):
            print(f"[{index}/{total_files}] {Fore.RED}Error: File does not exist: {file_path}")
            failed += 1
            continue
            
        basename = os.path.basename(file_path)
        print(f"[{index}/{total_files}] {Fore.CYAN}Processing: {basename}...")
        
        # Determine output filename (change extension to .md)
        md_filename = os.path.splitext(basename)[0] + ".md"
        dest_path = get_unique_filename(output_dir, md_filename)
        dest_basename = os.path.basename(dest_path)
        
        start_time = time.time()
        try:
            result = md.convert(file_path)
            with open(dest_path, "w", encoding="utf-8") as f:
                f.write(result.text_content)
                
            elapsed = time.time() - start_time
            # If the filename was changed due to duplicates, let the user know
            if dest_basename != md_filename:
                print(f"      {Fore.GREEN}✓ Converted and saved as: {dest_basename} (renamed to avoid conflict) in {elapsed:.2f}s")
            else:
                print(f"      {Fore.GREEN}✓ Converted and saved as: {dest_basename} in {elapsed:.2f}s")
            successful += 1
        except Exception as e:
            elapsed = time.time() - start_time
            print(f"      {Fore.RED}✗ Failed to convert {basename} in {elapsed:.2f}s: {e}")
            failed += 1
            
    print(f"\n{Fore.CYAN}==================================================")
    print(f"Summary: {Fore.GREEN}{successful} succeeded{Style.RESET_ALL}, {Fore.RED}{failed} failed{Style.RESET_ALL} out of {total_files} total.")
    print(f"{Fore.CYAN}==================================================")
    
    # Exit with code 1 if there were failures, so batch file pauses on failure
    if failed > 0:
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()
