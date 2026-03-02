from PIL import Image, ImageDraw, ImageFont
import os

class FacebookThumbnailGenerator:
    def __init__(self):
        # Facebook recommended thumbnail dimensions
        self.width = 1200
        self.height = 628
        
        # Default colors
        self.bg_color = (41, 128, 185)  # Blue background
        self.text_color = (255, 255, 255)  # White text
        self.accent_color = (52, 152, 219)  # Light blue accent
        
    def create_thumbnail(self, title, subtitle="", episode_number="", output_filename="thumbnail.png"):
        """
        Create a Facebook thumbnail for your algorithms course
        
        Args:
            title: Main title (e.g., "Binary Search Algorithm")
            subtitle: Optional subtitle (e.g., "Episode 5")
            episode_number: Episode number (e.g., "05")
            output_filename: Output file name
        """
        # Create image with background
        img = Image.new('RGB', (self.width, self.height), self.bg_color)
        draw = ImageDraw.Draw(img)
        
        # Try to load fonts (fallback to default if not available)
        try:
            # Try to use common system fonts
            title_font = ImageFont.truetype("arial.ttf", 60)
            subtitle_font = ImageFont.truetype("arial.ttf", 40)
            episode_font = ImageFont.truetype("arial.ttf", 30)
        except:
            # Use default font if system fonts not available
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            episode_font = ImageFont.load_default()
        
        # Add decorative elements
        self._add_decorative_elements(draw)
        
        # Add episode number if provided
        if episode_number:
            episode_text = f"Episode {episode_number}"
            draw.text((50, 50), episode_text, fill=self.accent_color, font=episode_font)
        
        # Calculate text positioning
        title_y = self.height // 2 - 50
        subtitle_y = title_y + 80
        
        # Add main title (with word wrap if needed)
        self._add_wrapped_text(draw, title, title_y, title_font, self.text_color)
        
        # Add subtitle if provided
        if subtitle:
            self._add_wrapped_text(draw, subtitle, subtitle_y, subtitle_font, self.accent_color)
        
        # Add "Algorithms Course" branding
        branding_text = "Algorithms Course"
        draw.text((50, self.height - 80), branding_text, fill=self.text_color, font=subtitle_font)
        
        # Save the image
        img.save(output_filename)
        print(f"Thumbnail saved as: {output_filename}")
        
    def _add_decorative_elements(self, draw):
        """Add decorative elements to make thumbnail more appealing"""
        # Add geometric patterns
        for i in range(0, self.width, 100):
            draw.line([(i, 0), (i + 50, 50)], fill=self.accent_color, width=2)
        
        # Add bottom border
        draw.rectangle([0, self.height - 20, self.width, self.height], fill=self.accent_color)
        
    def _add_wrapped_text(self, draw, text, y_position, font, color):
        """Add text with automatic word wrapping"""
        max_width = self.width - 100
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            text_width = bbox[2] - bbox[0]
            
            if text_width <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Draw each line
        for i, line in enumerate(lines):
            x = 50
            y = y_position + (i * 70)
            draw.text((x, y), line, fill=color, font=font)

def create_sample_thumbnails():
    """Create sample thumbnails for common algorithm topics"""
    generator = FacebookThumbnailGenerator()
    
    samples = [
        {
            "title": "Binary Search Algorithm",
            "subtitle": "Efficient Search in Sorted Arrays",
            "episode_number": "01",
            "filename": "binary_search_thumbnail.png"
        },
        {
            "title": "Quick Sort",
            "subtitle": "Divide and Conquer Sorting",
            "episode_number": "02", 
            "filename": "quick_sort_thumbnail.png"
        },
        {
            "title": "Dynamic Programming",
            "subtitle": "Memoization and Tabulation",
            "episode_number": "03",
            "filename": "dynamic_programming_thumbnail.png"
        },
        {
            "title": "Graph Traversal",
            "subtitle": "BFS and DFS Algorithms",
            "episode_number": "04",
            "filename": "graph_traversal_thumbnail.png"
        }
    ]
    
    for sample in samples:
        generator.create_thumbnail(
            title=sample["title"],
            subtitle=sample["subtitle"],
            episode_number=sample["episode_number"],
            output_filename=sample["filename"]
        )

if __name__ == "__main__":
    # Create sample thumbnails
    create_sample_thumbnails()
    
    # Custom thumbnail example
    generator = FacebookThumbnailGenerator()
    generator.create_thumbnail(
        title="Your Custom Algorithm Topic",
        subtitle="Custom Subtitle Here",
        episode_number="05",
        output_filename="custom_thumbnail.png"
    )
