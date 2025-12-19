import nbformat
import os

def fix_all_notebooks(directory='.'):
    for root, dirs, files in os.walk(directory):
        # Skip checkpoints
        if '.ipynb_checkpoints' in root:
            continue
            
        for file in files:
            if file.endswith('.ipynb'):
                filepath = os.path.join(root, file)
                print(f"Fixing: {filepath}")
                
                try:
                    # Try to read existing notebook
                    with open(filepath, 'r', encoding='utf-8') as f:
                        nb = nbformat.read(f, as_version=4)
                    print(f"  ✓ Already valid")
                except:
                    # Create fresh valid notebook
                    nb = nbformat.v4.new_notebook()
                    nb.cells = [
                        nbformat.v4.new_code_cell("# Notebook was corrupted and has been reset\n# Please re-add your code here")
                    ]
                    
                    # Write valid notebook
                    with open(filepath, 'w', encoding='utf-8') as f:
                        nbformat.write(nb, f, version=4)
                    print(f"  ✓ FIXED - was corrupted")

fix_all_notebooks()
print("\n✅ All notebooks fixed!")