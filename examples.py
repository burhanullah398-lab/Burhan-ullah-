"""
Example usage of the bulk image generator
"""

from bulk_image_generator import BulkImageGenerator


def example_random_images():
    """Example: Generate random colored images"""
    print("=" * 50)
    print("Generating Random Images")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/random')
    results = generator.generate_random_images(
        count=10,
        width=800,
        height=600,
        output_format='png',
        prefix='random'
    )
    
    stats = generator.get_statistics()
    print(f"\nGenerated {stats['total_images']} images")
    print(f"Total size: {stats['total_size_mb']} MB\n")


def example_gradient_images():
    """Example: Generate gradient images"""
    print("=" * 50)
    print("Generating Gradient Images")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/gradient')
    
    for gradient_type in ['linear', 'radial', 'diagonal']:
        results = generator.generate_gradient_images(
            count=5,
            width=800,
            height=600,
            output_format='png',
            gradient_type=gradient_type,
            prefix=f'gradient_{gradient_type}'
        )
        print(f"Generated {len(results)} {gradient_type} gradient images")
    
    stats = generator.get_statistics()
    print(f"\nTotal generated: {stats['total_images']} images")
    print(f"Total size: {stats['total_size_mb']} MB\n")


def example_pattern_images():
    """Example: Generate pattern images"""
    print("=" * 50)
    print("Generating Pattern Images")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/patterns')
    
    for pattern_type in ['checkerboard', 'stripes', 'circles', 'noise']:
        results = generator.generate_pattern_images(
            count=5,
            width=800,
            height=600,
            output_format='png',
            pattern_type=pattern_type,
            prefix=f'pattern_{pattern_type}'
        )
        print(f"Generated {len(results)} {pattern_type} pattern images")
    
    stats = generator.get_statistics()
    print(f"\nTotal generated: {stats['total_images']} images")
    print(f"Total size: {stats['total_size_mb']} MB\n")


def example_text_images():
    """Example: Generate text overlay images"""
    print("=" * 50)
    print("Generating Text Overlay Images")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/text')
    
    texts = [
        'Welcome to Image Generation',
        'Python Bulk Image Generator',
        'High Performance Processing',
        'Parallel Generation',
        'Easy to Use API'
    ]
    
    results = generator.generate_text_overlay_images(
        texts=texts,
        width=800,
        height=600,
        output_format='png',
        prefix='text'
    )
    
    print(f"Generated {len(results)} text overlay images")
    stats = generator.get_statistics()
    print(f"Total size: {stats['total_size_mb']} MB\n")


def example_mixed_generation():
    """Example: Generate mixed types of images"""
    print("=" * 50)
    print("Generating Mixed Image Types")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/mixed')
    
    # Generate random images
    random_results = generator.generate_random_images(count=5, prefix='mixed_random')
    print(f"Generated {len(random_results)} random images")
    
    # Generate gradient images
    gradient_results = generator.generate_gradient_images(count=5, prefix='mixed_gradient')
    print(f"Generated {len(gradient_results)} gradient images")
    
    # Generate pattern images
    pattern_results = generator.generate_pattern_images(count=5, prefix='mixed_pattern')
    print(f"Generated {len(pattern_results)} pattern images")
    
    # Save manifest
    manifest_path = generator.save_manifest()
    print(f"\nManifest saved to: {manifest_path}")
    
    # Get statistics
    stats = generator.get_statistics()
    print(f"\n--- Statistics ---")
    print(f"Total images: {stats['total_images']}")
    print(f"Formats: {stats['formats']}")
    print(f"Total size: {stats['total_size_mb']} MB")
    print(f"Output directory: {stats['output_directory']}\n")


def example_large_batch():
    """Example: Generate large batch of images"""
    print("=" * 50)
    print("Generating Large Batch (100 images)")
    print("=" * 50)
    
    generator = BulkImageGenerator(output_dir='./output/large_batch', max_workers=8)
    
    results = generator.generate_random_images(
        count=100,
        width=400,
        height=300,
        output_format='jpg',
        prefix='batch'
    )
    
    stats = generator.get_statistics()
    print(f"Generated {stats['total_images']} images")
    print(f"Total size: {stats['total_size_mb']} MB")
    print(f"Using {generator.max_workers} parallel workers\n")


if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("Bulk Image Generator - Examples")
    print("=" * 50 + "\n")
    
    # Run examples
    example_random_images()
    example_gradient_images()
    example_pattern_images()
    example_text_images()
    example_mixed_generation()
    example_large_batch()
    
    print("=" * 50)
    print("All examples completed!")
    print("=" * 50)
