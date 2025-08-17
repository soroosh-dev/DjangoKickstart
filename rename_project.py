import os
import re
import shutil
from pathlib import Path

def update_file_content(file_path, old_name, new_name):
    """Update content of a file by replacing old_name with new_name."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Replace all occurrences of old_name with new_name
        updated_content = content.replace(old_name, new_name)
        
        # For Python files, also handle imports with dots
        if file_path.suffix == '.py':
            updated_content = re.sub(
                fr'(from|import)\s+{re.escape(old_name)}\\b',
                fr'\1 {new_name}',
                updated_content
            )
        
        if content != updated_content:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(updated_content)
            return True
        return False
    except Exception as e:
        print(f"Error updating {file_path}: {e}")
        return False

def rename_project():
    # Get current and new project names
    current_name = "djkickstart"
    new_name = input("Enter the new project name (lowercase, no spaces): ").strip()
    
    if not new_name or not new_name.replace('_', '').isalnum():
        print("Error: Project name must be alphanumeric (can contain underscores).")
        return
    
    base_dir = Path(__file__).parent.absolute()
    current_dir = base_dir / current_name
    new_dir = base_dir / new_name
    
    if not current_dir.exists():
        print(f"Error: Could not find project directory: {current_dir}")
        return
    
    if new_dir.exists():
        print(f"Error: Directory already exists: {new_dir}")
        return
    
    # Files that need to be updated
    files_to_update = [
        'manage.py',
        'config/base.py',
        f'{current_name}/asgi.py',
        f'{current_name}/settings.py',
        f'{current_name}/urls.py',
        f'{current_name}/wsgi.py',
        'project_docs/PROJECT_STRUCTURE.md'
    ]
    
    print("\nUpdating files...")
    updated_files = 0
    
    # First, update all files with the new name
    for file_path in files_to_update:
        full_path = base_dir / file_path
        if full_path.exists():
            if update_file_content(full_path, current_name, new_name):
                print(f"Updated: {file_path}")
                updated_files += 1
    
    # Then rename the project directory
    try:
        os.rename(str(current_dir), str(new_dir))
        print(f"\nRenamed directory: {current_name} -> {new_name}")
        
        # Update the files_to_update list with the new directory name
        files_to_update = [
            f'{new_name}/asgi.py',
            f'{new_name}/settings.py',
            f'{new_name}/urls.py',
            f'{new_name}/wsgi.py'
        ]
        
        # Verify all files were updated correctly
        for file_path in files_to_update:
            full_path = base_dir / file_path
            if full_path.exists() and current_name in full_path.read_text():
                print(f"Warning: {file_path} may still contain old project name")
        
        print(f"\nSuccessfully updated {updated_files} files and renamed project to '{new_name}'.")
        print("\nNext steps:")
        print(f"1. Update any environment variables that reference '{current_name}'")
        print(f"2. Update your IDE's project settings if needed")
        print(f"3. Run 'python manage.py check' to verify the project setup")
        
    except Exception as e:
        print(f"\nError renaming directory: {e}")
        print("Please check file permissions and make sure the directory is not in use.")

if __name__ == "__main__":
    print("Django Project Rename Tool")
    print("==========================\n")
    print("This script will help you rename your Django project.")
    print("Please make sure to commit or backup your changes before proceeding.\n")
    
    confirm = input("Do you want to continue? (y/n): ").strip().lower()
    if confirm == 'y':
        rename_project()
    else:
        print("Operation cancelled.")
