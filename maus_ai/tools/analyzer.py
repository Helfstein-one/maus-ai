import os
from pathlib import Path
from typing import List

class RepoAnalyzer:
    """
    Analyzes local directory structure to provide a project map to Gemini.
    """
    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)

    def get_directory_tree(self, ignore_dirs: List[str] = None) -> str:
        """
        Returns a string representation of the directory tree.
        """
        if ignore_dirs is None:
            ignore_dirs = ['.git', '__pycache__', 'venv', '.venv', 'node_modules']

        tree_str = []
        
        for root, dirs, files in os.walk(self.root_dir):
            # Mutate dirs in place to ignore specific directories
            dirs[:] = [d for d in dirs if d not in ignore_dirs]
            
            level = str(root).replace(str(self.root_dir), '').count(os.sep)
            indent = ' ' * 4 * level
            tree_str.append(f"{indent}{os.path.basename(root)}/")
            
            subindent = ' ' * 4 * (level + 1)
            for f in files:
                tree_str.append(f"{subindent}{f}")
                
        return '\n'.join(tree_str)
