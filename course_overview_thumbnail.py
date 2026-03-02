from PIL import Image, ImageDraw, ImageFont
import os

class CourseOverviewThumbnailGenerator:
    def __init__(self):
        # Facebook recommended thumbnail dimensions
        self.width = 1200
        self.height = 628
        
        # Course colors
        self.bg_color = (44, 62, 80)  # Dark blue background
        self.text_color = (255, 255, 255)  # White text
        self.accent_color = (52, 152, 219)  # Light blue accent
        self.highlight_color = (241, 196, 15)  # Gold highlight
        
    def create_course_overview_thumbnail(self, output_filename="algorithms_course_overview.png"):
        """
        Create a comprehensive course overview thumbnail
        """
        # Create image with background
        img = Image.new('RGB', (self.width, self.height), self.bg_color)
        draw = ImageDraw.Draw(img)
        
        # Try to load fonts
        try:
            title_font = ImageFont.truetype("arial.ttf", 48)
            subtitle_font = ImageFont.truetype("arial.ttf", 32)
            topic_font = ImageFont.truetype("arial.ttf", 24)
            small_font = ImageFont.truetype("arial.ttf", 20)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            topic_font = ImageFont.load_default()
            small_font = ImageFont.load_default()
        
        # Add header
        self._add_header(draw, title_font, subtitle_font)
        
        # Add course modules
        self._add_course_modules(draw, topic_font)
        
        # Add footer
        self._add_footer(draw, small_font)
        
        # Add decorative elements
        self._add_decorative_elements(draw)
        
        # Save the image
        img.save(output_filename)
        print(f"Course overview thumbnail saved as: {output_filename}")
        
    def _add_header(self, draw, title_font, subtitle_font):
        """Add header with course title"""
        # Main title
        title = "MASTER ALGORITHMS"
        title_bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        title_x = (self.width - title_width) // 2
        
        draw.text((title_x, 40), title, fill=self.text_color, font=title_font)
        
        # Subtitle
        subtitle = "Complete Programming Course"
        subtitle_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
        subtitle_x = (self.width - subtitle_width) // 2
        
        draw.text((subtitle_x, 95), subtitle, fill=self.accent_color, font=subtitle_font)
        
    def _add_course_modules(self, draw, topic_font):
        """Add course modules/topics"""
        modules = [
            "📊 Data Structures",
            "🔍 Search Algorithms", 
            "📈 Sorting Algorithms",
            "🎯 Dynamic Programming",
            "🌐 Graph Algorithms",
            "⚡ Optimization Techniques"
        ]
        
        # Position modules in a grid
        start_x = 80
        start_y = 160
        col_width = 350
        row_height = 60
        
        for i, module in enumerate(modules):
            row = i // 2
            col = i % 2
            
            x = start_x + (col * col_width)
            y = start_y + (row * row_height)
            
            # Add module background
            draw.rectangle([x - 10, y - 5, x + 320, y + 35], 
                          fill=(52, 73, 94), outline=self.accent_color, width=2)
            
            # Add module text
            draw.text((x, y), module, fill=self.text_color, font=topic_font)
            
    def _add_footer(self, draw, small_font):
        """Add footer with additional info"""
        footer_text = "🎓 12 Episodes • 6+ Hours Content • Beginner to Advanced"
        footer_bbox = draw.textbbox((0, 0), footer_text, font=small_font)
        footer_width = footer_bbox[2] - footer_bbox[0]
        footer_x = (self.width - footer_width) // 2
        
        draw.text((footer_x, self.height - 60), footer_text, 
                 fill=self.highlight_color, font=small_font)
        
        # Call to action
        cta_text = "Start Learning Today!"
        cta_bbox = draw.textbbox((0, 0), cta_text, font=small_font)
        cta_width = cta_bbox[2] - cta_bbox[0]
        cta_x = (self.width - cta_width) // 2
        
        draw.text((cta_x, self.height - 35), cta_text, 
                 fill=self.text_color, font=small_font)
        
    def _add_decorative_elements(self, draw):
        """Add decorative elements"""
        # Top border
        draw.rectangle([0, 0, self.width, 10], fill=self.accent_color)
        
        # Bottom border
        draw.rectangle([0, self.height - 10, self.width, self.height], fill=self.accent_color)
        
        # Side accents
        for i in range(0, self.height, 50):
            draw.line([(0, i), (20, i + 20)], fill=self.accent_color, width=2)
            draw.line([(self.width, i), (self.width - 20, i + 20)], fill=self.accent_color, width=2)

if __name__ == "__main__":
    generator = CourseOverviewThumbnailGenerator()
    generator.create_course_overview_thumbnail()
