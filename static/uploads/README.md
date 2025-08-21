# 📤 User Uploads Directory

This directory stores user-uploaded images for virtual try-on processing.

## 📁 Directory Purpose

- **Function**: Temporary storage for user-submitted photos
- **File Types**: JPG, PNG, JPEG image files
- **Access**: Managed by the application automatically
- **Cleanup**: Files can be safely deleted periodically

## 🔄 File Lifecycle

1. **Upload**: User selects image through web interface
2. **Processing**: Image is processed for virtual try-on
3. **Storage**: Temporary storage during session
4. **Cleanup**: Files can be removed after processing

## 🧹 Maintenance

To clean up old uploads:
```bash
# Remove all uploaded files (Windows)
del /q static\uploads\*.*

# Remove all uploaded files (Linux/Mac)
rm static/uploads/*
```

## 🚫 Git Ignore

This directory's contents are ignored by Git (except this README) to prevent:
- Committing personal user photos
- Repository bloat from large image files
- Privacy violations

## ⚠️ Important Notes

- **Privacy**: Never commit user-uploaded images to version control
- **Security**: Validate all uploaded files for security
- **Storage**: Monitor disk space usage for large volumes
- **Backup**: Consider if user data backup is needed
