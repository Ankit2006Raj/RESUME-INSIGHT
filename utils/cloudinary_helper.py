"""
Cloudinary Helper - Resume File Storage
Handles upload, download, and deletion of resume files in Cloudinary
"""

import os
import cloudinary
import cloudinary.uploader
import cloudinary.api
from werkzeug.utils import secure_filename
from datetime import datetime

# Initialize Cloudinary
def init_cloudinary():
    """Initialize Cloudinary configuration from environment variables"""
    cloudinary.config(
        cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME'),
        api_key=os.getenv('CLOUDINARY_API_KEY'),
        api_secret=os.getenv('CLOUDINARY_API_SECRET'),
        secure=True
    )

def upload_resume_to_cloudinary(file, user_id):
    """
    Upload resume file to Cloudinary
    
    Args:
        file: File-like object (opened file handle)
        user_id: Integer user ID for organizing files
    
    Returns:
        dict: {
            'success': bool,
            'public_id': str,
            'secure_url': str,
            'original_filename': str,
            'file_size': int,
            'format': str,
            'error': str (if failed)
        }
    """
    print(f"[Cloudinary] Starting upload for user {user_id}")
    import sys
    sys.stdout.flush()
    
    try:
        # Get original filename from file object if available
        original_filename = getattr(file, 'name', 'resume.pdf')
        if '/' in original_filename:
            original_filename = original_filename.split('/')[-1]
        
        original_filename = secure_filename(original_filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        print(f"[Cloudinary] Original filename: {original_filename}")
        sys.stdout.flush()
        
        # Create a unique public_id: resumes/user_{id}/filename_{timestamp}
        name, ext = os.path.splitext(original_filename)
        public_id = f"resumes/user_{user_id}/{name}_{timestamp}"
        
        print(f"[Cloudinary] Public ID: {public_id}")
        sys.stdout.flush()
        
        # Ensure file pointer is at the beginning
        if hasattr(file, 'seek'):
            file.seek(0)
            print(f"[Cloudinary] File pointer reset to beginning")
            sys.stdout.flush()
        
        print(f"[Cloudinary] Calling cloudinary.uploader.upload...")
        sys.stdout.flush()
        
        # Upload to Cloudinary
        # resource_type='raw' for non-image files (PDF, DOCX, TXT)
        result = cloudinary.uploader.upload(
            file,
            resource_type='raw',
            public_id=public_id,
            folder=f"resumes/user_{user_id}",
            overwrite=False,
            invalidate=True,
            tags=[f"user_{user_id}", "resume", ext[1:] if ext else "unknown"]
        )
        
        print(f"[Cloudinary] Upload successful! URL: {result.get('secure_url')}")
        print(f"[Cloudinary] Result keys: {list(result.keys())}")
        sys.stdout.flush()
        
        # For raw files, format might not be in the response, so we extract it from filename
        file_format = result.get('format') or (ext[1:] if ext else 'pdf')
        
        return {
            'success': True,
            'public_id': result['public_id'],
            'secure_url': result['secure_url'],
            'original_filename': original_filename,
            'file_size': result.get('bytes', 0),
            'format': file_format,
            'created_at': result.get('created_at', datetime.now().isoformat())
        }
    
    except cloudinary.exceptions.Error as e:
        print(f"[Cloudinary] Cloudinary Error: {e}")
        import traceback
        traceback.print_exc()
        sys.stdout.flush()
        return {
            'success': False,
            'error': f"Cloudinary upload error: {str(e)}"
        }
    except Exception as e:
        print(f"[Cloudinary] General Exception: {e}")
        import traceback
        traceback.print_exc()
        sys.stdout.flush()
        return {
            'success': False,
            'error': f"Upload error: {str(e)}\n{traceback.format_exc()}"
        }

def download_resume_from_cloudinary(public_id):
    """
    Get the secure URL for downloading a resume from Cloudinary
    
    Args:
        public_id: Cloudinary public_id of the file
    
    Returns:
        dict: {
            'success': bool,
            'secure_url': str,
            'error': str (if failed)
        }
    """
    try:
        # Get resource details
        resource = cloudinary.api.resource(public_id, resource_type='raw')
        
        return {
            'success': True,
            'secure_url': resource['secure_url'],
            'format': resource.get('format', 'unknown'),
            'bytes': resource.get('bytes', 0)
        }
    
    except cloudinary.exceptions.NotFound:
        return {
            'success': False,
            'error': 'File not found in Cloudinary'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Download error: {str(e)}"
        }

def delete_resume_from_cloudinary(public_id):
    """
    Delete a resume file from Cloudinary
    
    Args:
        public_id: Cloudinary public_id of the file
    
    Returns:
        dict: {
            'success': bool,
            'error': str (if failed)
        }
    """
    try:
        result = cloudinary.uploader.destroy(public_id, resource_type='raw', invalidate=True)
        
        if result.get('result') == 'ok':
            return {'success': True}
        else:
            return {
                'success': False,
                'error': f"Cloudinary deletion failed: {result.get('result')}"
            }
    
    except Exception as e:
        return {
            'success': False,
            'error': f"Deletion error: {str(e)}"
        }

def cleanup_old_cloudinary_resumes(user_id, keep_count=10):
    """
    Clean up old resume files from Cloudinary for a specific user
    
    Args:
        user_id: Integer user ID
        keep_count: Number of most recent files to keep
    
    Returns:
        dict: {
            'success': bool,
            'deleted_count': int,
            'error': str (if failed)
        }
    """
    try:
        # Get all resumes for this user
        folder_path = f"resumes/user_{user_id}"
        
        # List all resources in the user's folder
        resources = cloudinary.api.resources(
            type='upload',
            resource_type='raw',
            prefix=folder_path,
            max_results=500
        )
        
        files = resources.get('resources', [])
        
        # Sort by created_at (oldest first)
        files.sort(key=lambda x: x.get('created_at', ''))
        
        # Delete old files (keep only the most recent ones)
        deleted_count = 0
        if len(files) > keep_count:
            files_to_delete = files[:-keep_count]  # All except last 'keep_count'
            
            for file in files_to_delete:
                delete_result = delete_resume_from_cloudinary(file['public_id'])
                if delete_result['success']:
                    deleted_count += 1
        
        return {
            'success': True,
            'deleted_count': deleted_count,
            'total_files': len(files),
            'remaining_files': len(files) - deleted_count
        }
    
    except Exception as e:
        return {
            'success': False,
            'deleted_count': 0,
            'error': f"Cleanup error: {str(e)}"
        }

def is_cloudinary_configured():
    """Check if Cloudinary is properly configured"""
    return all([
        os.getenv('CLOUDINARY_CLOUD_NAME'),
        os.getenv('CLOUDINARY_API_KEY'),
        os.getenv('CLOUDINARY_API_SECRET')
    ])
