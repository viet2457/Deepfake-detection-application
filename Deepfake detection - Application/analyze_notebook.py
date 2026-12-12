import json
import re

def analyze_notebook(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            nb = json.load(f)
        
        print(f"Analyzing {filepath}...")
        
        for i, cell in enumerate(nb.get('cells', [])):
            if cell.get('cell_type') == 'code':
                source = ''.join(cell.get('source', []))
                # Search for keywords
                if re.search(r'(tensorflow|keras|pip install|import)', source, re.IGNORECASE):
                    with open('notebook_results.txt', 'a', encoding='utf-8') as out:
                        out.write(f"\n--- Cell {i} ---\n")
                        out.write(source.strip() + "\n")
                    
    except Exception as e:
        with open('notebook_results.txt', 'a', encoding='utf-8') as out:
            out.write(f"Error reading notebook: {e}\n")

if __name__ == "__main__":
    # The file path inside the container will be /app/Deepfake.ipynb if mapped, 
    # but currently docker-compose.yml does NOT mount volumes (I removed them).
    # So I need to COPY the notebook into the image or read it from the build context if I run locally?
    # Wait, I am running on the HOST machine (Windows) ideally if python is available, 
    # OR I need to mount the notebook to the container to read it.
    # The user has the file at e:\Deepfake detection - Application\Deepfake.ipynb
    
    # Let's try to read it from the current directory assuming I run this script from the project root on Host?
    # Or if I run via docker, I need to mount it.
    
    # Since I don't know if python is on Host, I'll assume Docker is the way.
    # To use Docker, I need to mount the file.
    # "docker-compose run --rm -v 'e:\Deepfake detection - Application\Deepfake.ipynb:/app/Deepfake.ipynb' backend python analyze_notebook.py"
    
    # But wait, I can try running python on host first. It's faster.
    # If not found, I'll fallback.
    
    analyze_notebook('Deepfake.ipynb')
