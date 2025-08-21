# 👁️ Preview Images Directory

This directory stores mask preview images and intermediate processing visualizations.

## 📁 Directory Purpose

- **Function**: Storage for mask previews and intermediate processing steps
- **File Types**: PNG, JPG images showing detected regions and masks
- **Content**: Visual previews of AI detection areas before final processing
- **Access**: Used by application to show users what regions will be modified

## 🎭 File Contents

### Mask Previews
- **Region Masks**: Upper body and lower body detection areas
- **Preview Overlays**: Visual representation of detected clothing regions
- **Debug Visualizations**: Intermediate processing steps for troubleshooting

### Processing Aids
- **Segmentation Maps**: Body part detection results
- **ROI Highlights**: Regions of Interest visualization
- **Confidence Maps**: Detection confidence visualizations

## 🔄 File Lifecycle

1. **Upload**: User uploads original image
2. **Detection**: AI analyzes image for clothing regions
3. **Preview Generation**: Mask preview images created
4. **Display**: Previews shown to user for validation
5. **Processing**: Previews guide final try-on generation
6. **Cleanup**: Preview files can be cleaned after processing

## 🎯 Use Cases

- **User Validation**: Let users see what areas will be modified
- **Quality Control**: Verify detection accuracy before processing
- **Debugging**: Troubleshoot detection issues
- **Transparency**: Show users how the AI "sees" their image

## 🧹 Maintenance

To manage preview files:
```bash
# Check preview file status
ls -la static/previews/         # Linux/Mac
dir static\previews\            # Windows

# Clean up old previews
find static/previews/ -type f -mtime +1 -delete    # Linux/Mac (1 day old)
forfiles /p static\previews /m *.* /d -1 /c "cmd /c del @path"  # Windows

# Clean specific file patterns
rm static/previews/mask_*.png   # Remove mask preview files
```

## 📊 File Characteristics

- **Size**: Generally smaller than results (100KB - 1MB)
- **Format**: PNG for transparency support in masks
- **Temporary**: Usually safe to delete after processing
- **Volume**: One or more preview files per user upload

## 🚫 Git Ignore

This directory's contents are ignored by Git because:
- Preview files are temporary/intermediate
- They can be regenerated from source images
- No need to version control processing artifacts
- Reduces repository size and complexity

## ⚡ Performance Tips

- **Async Generation**: Generate previews asynchronously
- **Caching**: Cache previews for repeat requests
- **Cleanup**: Regular cleanup prevents directory bloat
- **Optimization**: Compress preview images for faster loading

## 🛠️ Development Notes

When working with preview functionality:
- Test mask generation accuracy
- Validate preview display in UI
- Ensure preview-to-final consistency
- Monitor preview generation performance
