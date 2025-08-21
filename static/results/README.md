# 🎨 Generated Results Directory

This directory stores AI-generated virtual try-on results and final output images.

## 📁 Directory Purpose

- **Function**: Storage for completed virtual try-on generations
- **File Types**: PNG, JPG image files with try-on results
- **Content**: AI-generated images showing clothing applied to users
- **Access**: Read by application to display results to users

## 🎭 File Contents

### Generated Images
- **Format**: Usually PNG for better quality
- **Naming**: Timestamped or session-based filenames
- **Content**: Original image with AI-applied clothing
- **Quality**: High-resolution outputs from Stable Diffusion

### Metadata
- Generation parameters used
- Processing timestamps
- Original image references

## 🔄 File Lifecycle

1. **Generation**: AI model creates virtual try-on result
2. **Storage**: Result saved to this directory
3. **Display**: Shown to user in web interface
4. **Download**: User can download final results
5. **Cleanup**: Files accumulate and may need periodic cleanup

## 🧹 Maintenance

To manage result files:
```bash
# View file sizes and count
ls -la static/results/          # Linux/Mac
dir static\results\             # Windows

# Clean up old results (older than 7 days)
find static/results/ -type f -mtime +7 -delete    # Linux/Mac
forfiles /p static\results /m *.* /d -7 /c "cmd /c del @path"  # Windows

# Selective cleanup by date or pattern
```

## 📊 Storage Considerations

- **File Size**: Results typically 1-5MB per image
- **Accumulation**: Files accumulate over time with usage
- **Disk Space**: Monitor available storage regularly
- **Performance**: Large numbers of files may slow directory access

## 🚫 Git Ignore

This directory's contents are ignored by Git to prevent:
- Repository bloat from large image files
- Committing generated content instead of source code
- Performance issues with many binary files

## 💡 Best Practices

- **Regular Cleanup**: Implement automated cleanup policies
- **Archive Important Results**: Save exceptional results separately
- **Monitor Usage**: Track storage growth and user patterns
- **Backup Strategy**: Consider if generated results need backup
